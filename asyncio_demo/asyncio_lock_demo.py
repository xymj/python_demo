
import asyncio

# 共享资源

# counter = 0
#
# 这行代码在 模块顶层执行，此时还没有运行任何事件循环（asyncio.run() 尚未调用）。
# 而在 Python 3.9 及以下版本中，asyncio.Lock() 必须绑定到当前正在运行的事件循环。当你在 asyncio.run(main()) 内部使用这个“提前创建”的锁时，它关联的是旧的或不存在的事件循环，而 asyncio.run() 会创建一个新的、临时的事件循环，导致“Future attached to a different loop”错误。
# ✅ 从 Python 3.10 开始，这个问题被修复了（bpo-42725），asyncio.Lock() 可以在无 loop 时延迟绑定，因此你的代码在 Python 3.10+ 中能正常运行。
# 但你在 Python 3.9 环境下运行，所以会报错。
# lock = asyncio.Lock()  # 注意：必须在事件循环中使用
#
# async def worker(name):
#     global counter
#     for _ in range(3):
#         async with lock:  # 异步获取锁（挂起协程，不阻塞线程）
#             current = counter
#             await asyncio.sleep(0.1)  # 模拟异步 I/O
#             counter = current + 1
#             print(f"{name} set counter to {counter}")
#
# async def main():
#     # 并发运行两个协程
#     await asyncio.gather(
#         worker("Worker-1"),
#         worker("Worker-2")
#     )
#
# asyncio.run(main())
# print("Final counter:", counter)

import asyncio

counter = 0

async def worker(name, lock):  # 通过参数传入 lock
    global counter
    for _ in range(3):
        async with lock:
            current = counter
            await asyncio.sleep(0.1)
            counter = current + 1
            print(f"{name} set counter to {counter}")

async def main():
    lock = asyncio.Lock()  # ✅ 在事件循环中创建！
    await asyncio.gather(
        worker("Worker-1", lock),
        worker("Worker-2", lock)
    )

asyncio.run(main())
print("Final counter:", counter)



"""
在 Python 中，`asyncio.Lock()` 和 `threading.Lock()` 虽然都叫“锁”，但它们**适用于完全不同的并发模型**，不能混用。下面从原理、使用场景、语法、性能等方面详细对比，并附上清晰示例。

---

## 一、核心区别概览

| 特性 | `threading.Lock()` | `asyncio.Lock()` |
|------|-------------------|------------------|
| **并发模型** | 多线程（Thread-based） | 协程（Coroutine / Async IO） |
| **阻塞行为** | 阻塞当前**操作系统线程** | 阻塞当前**协程**（不阻塞线程） |
| **适用环境** | 普通函数、多线程程序 | `async def` 协程、`await` 上下文 |
| **能否跨线程使用** | ✅ 是线程同步原语 | ❌ **不能跨线程**，仅限单线程内协程间同步 |
| **是否可重入** | ❌ 不可重入（同一线程重复 acquire 会死锁） | ❌ 同样不可重入 |
| **底层实现** | 基于操作系统线程锁（如 pthread mutex） | 基于事件循环的 Future/Task |

> 📌 **关键原则**：
> - 在 **多线程** 程序中 → 用 `threading.Lock`
> - 在 **async/await 协程** 程序中 → 用 `asyncio.Lock`

---

## 二、详细使用示例

### ✅ 示例 1：`threading.Lock()` —— 多线程场景

```python
import threading
import time

# 共享资源
counter = 0
lock = threading.Lock()

def worker(name):
    global counter
    for _ in range(3):
        with lock:  # 获取锁（阻塞线程）
            current = counter
            time.sleep(0.1)  # 模拟耗时操作
            counter = current + 1
            print(f"{name} set counter to {counter}")

# 创建两个线程
t1 = threading.Thread(target=worker, args=("Thread-1",))
t2 = threading.Thread(target=worker, args=("Thread-2",))

t1.start()
t2.start()
t1.join()
t2.join()

print("Final counter:", counter)
```

**输出（顺序执行，无竞争）：**
```
Thread-1 set counter to 1
Thread-1 set counter to 2
Thread-1 set counter to 3
Thread-2 set counter to 4
Thread-2 set counter to 5
Thread-2 set counter to 6
Final counter: 6
```

✅ 如果去掉 `with lock`，输出可能混乱（如 `counter=2` 被覆盖）。

---

### ✅ 示例 2：`asyncio.Lock()` —— 异步协程场景

```python
import asyncio

# 共享资源
counter = 0
lock = asyncio.Lock()  # 注意：必须在事件循环中使用

async def worker(name):
    global counter
    for _ in range(3):
        async with lock:  # 异步获取锁（挂起协程，不阻塞线程）
            current = counter
            await asyncio.sleep(0.1)  # 模拟异步 I/O
            counter = current + 1
            print(f"{name} set counter to {counter}")

async def main():
    # 并发运行两个协程
    await asyncio.gather(
        worker("Worker-1"),
        worker("Worker-2")
    )

asyncio.run(main())
print("Final counter:", counter)
```

**输出（顺序执行，无竞争）：**
```
Worker-1 set counter to 1
Worker-1 set counter to 2
Worker-1 set counter to 3
Worker-2 set counter to 4
Worker-2 set counter to 5
Worker-2 set counter to 6
Final counter: 6
```

✅ 如果去掉 `async with lock`，由于 `await asyncio.sleep()` 会让出控制权，两个协程会交叉执行，导致数据竞争。

---

## 三、错误混用示例（常见陷阱）

### ❌ 错误 1：在协程中用 `threading.Lock`

```python
import asyncio
import threading

lock = threading.Lock()
counter = 0

async def bad_worker():
    global counter
    with lock:  # ⚠️ 这会阻塞整个事件循环线程！
        await asyncio.sleep(1)  # 其他协程无法运行！
        counter += 1

# 结果：所有协程串行执行，失去并发优势
```

> 🔥 **后果**：`threading.Lock` 是**阻塞式**的，会卡住整个 Python 线程（包括事件循环），导致其他协程无法调度！

---

### ❌ 错误 2：在多线程中用 `asyncio.Lock`

```python
import threading
import asyncio

lock = asyncio.Lock()  # 在主线程创建

def thread_func():
    # 在子线程中尝试使用 asyncio.Lock
    async def inner():
        async with lock:
            pass
    asyncio.run(inner())  # ❌ RuntimeError: Lock is not attached to a loop

threading.Thread(target=thread_func).start()
```

> 🔥 **后果**：`asyncio.Lock` 绑定到特定事件循环，**不能跨线程使用**，会报错。

---

## 四、何时选择哪种锁？

| 场景 | 推荐锁类型 |
|------|----------|
| 使用 `threading.Thread`、`concurrent.futures.ThreadPoolExecutor` | `threading.Lock` |
| 使用 `async def`、`await`、`asyncio.create_task()` | `asyncio.Lock` |
| 混合使用线程和 asyncio（如在线程中运行 asyncio） | **需谨慎隔离**：每个线程有自己的事件循环，锁不能共享 |
| CPU 密集型任务（多进程） | 用 `multiprocessing.Lock` |

---

## 五、高级说明

### 1. `asyncio.Lock` 不是线程安全的！
即使你在多线程环境中每个线程有自己的事件循环，**也不能让多个线程共享同一个 `asyncio.Lock` 实例**。

### 2. 性能差异
- `threading.Lock`：涉及系统调用，上下文切换开销大
- `asyncio.Lock`：纯 Python 实现，基于事件循环调度，**开销极小**（适合高并发 I/O）

### 3. 可重入锁？
两者都**不支持可重入**。如果需要：
- 线程：用 `threading.RLock()`
- asyncio：目前标准库**没有** `asyncio.RLock`，需自行实现或避免嵌套加锁

---

## 六、总结

| 对比项 | `threading.Lock` | `asyncio.Lock` |
|-------|------------------|----------------|
| **世界** | 多线程世界 | 单线程协程世界 |
| **阻塞谁** | 阻塞 OS 线程 | 挂起当前协程 |
| **语法** | `with lock:` | `async with lock:` |
| **能否共存** | ❌ 不能互换使用 | ❌ |
| **适用代码** | 同步函数 | `async def` 函数 |

> ✅ **记住口诀**：
> **“线程用 threading，协程用 asyncio”**
> **“同步用 with，异步用 async with”**

正确选择锁类型，是编写高效、安全并发程序的关键！

"""