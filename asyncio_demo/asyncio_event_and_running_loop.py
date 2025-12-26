import asyncio
import time
import threading
from datetime import datetime
from typing import Optional


# 模拟一个耗时的阻塞操作（如文件处理、数据库查询、gc.collect等）
def blocking_task(task_id: int) -> str:
    """这是一个普通同步函数，会阻塞调用线程"""
    thread_name = threading.current_thread().name
    print(f"[{datetime.now()}] 任务 {task_id} 开始执行（线程: {thread_name}）")

    # 模拟耗时操作（CPU 或 I/O 阻塞）
    time.sleep(2)

    result = f"任务 {task_id} 完成"
    print(f"[{datetime.now()}] {result}（线程: {thread_name}）")
    return result


class SafeWorkerManager:
    """安全的后台任务管理器：支持启动、停止、执行阻塞任务"""

    def __init__(self):
        self._task: Optional[asyncio.Task] = None
        self._stop_event = asyncio.Event()  # ← 用于通知任务退出
        self._counter = 0

    async def start(self):
        """启动后台工作循环"""
        if self._task is not None:
            print("⚠️ 工作管理器已在运行")
            return

        self._stop_event.clear()
        self._task = asyncio.create_task(self._work_loop())
        print("✅ 后台工作管理器已启动")

    async def stop(self):
        """优雅停止后台任务"""
        if self._task is None:
            return

        print("🛑 请求停止后台任务...")
        self._stop_event.set()  # ← 发送停止信号！

        if not self._task.done():
            try:
                await self._task
            except asyncio.CancelledError:
                pass
        self._task = None
        print("⏹️ 后台任务已停止")

    async def _work_loop(self):
        """主工作循环：每5秒执行一次阻塞任务"""
        try:
            while not self._stop_event.is_set():
                # 等待5秒，但能被 stop_event 立即中断
                try:
                    await asyncio.wait_for(
                        self._stop_event.wait(),
                        timeout=3.0
                    )
                    break  # 收到停止信号，退出
                except asyncio.TimeoutError:
                    pass  # 超时，继续执行任务

                self._counter += 1
                task_id = self._counter

                # 👇 关键：获取当前事件循环，对应asyncio.run方法执行是创建的loop
                loop = asyncio.get_running_loop()

                # 👇 关键：将阻塞任务交给线程池执行
                try:
                    result = await loop.run_in_executor(
                        None,  # 使用默认线程池
                        blocking_task,  # 要执行的函数
                        task_id  # 函数参数
                    )
                    print(f"📬 主协程收到结果: {result}")
                except Exception as e:
                    print(f"❌ 执行任务 {task_id} 时出错: {e}")

        except asyncio.CancelledError:
            print("🌀 工作循环被取消")
            raise
        finally:
            print("🔚 工作循环结束")


# ========================
# 主程序入口
# ========================
async def main():
    manager = SafeWorkerManager()

    # 启动后台任务
    await manager.start()

    # 让程序运行12秒
    await asyncio.sleep(12)

    # 停止任务
    await manager.stop()

    print("👋 主程序结束")


if __name__ == "__main__":
    print(f"主线程: {threading.current_thread().name}")
    asyncio.run(main())



"""
下面我将 **详细解析 `asyncio.Event`、`asyncio.get_running_loop()` 和 `loop.run_in_executor()`** 的原理、作用，并提供一个完整的、可运行的 **综合 Demo**，展示它们如何协同工作。

---

## 一、核心组件详解

### 1. `asyncio.Event` —— 异步事件通知机制

#### ✅ 是什么？
- 一个**异步同步原语**，用于在协程之间传递“信号”
- 初始状态为 `unset`（False）
- 调用 `.set()` → 状态变为 `set`（True），唤醒所有等待者
- 调用 `.wait()` → 挂起当前协程，直到事件被 set
- 可通过 `.clear()` 重置为 unset

#### 🔧 核心方法
| 方法 | 作用 |
|------|------|
| `event.wait()` | 协程挂起，直到事件被 set |
| `event.set()` | 设置事件，唤醒所有等待协程 |
| `event.clear()` | 清除事件（设为 False） |
| `event.is_set()` | 返回当前状态（bool） |

#### 💡 使用场景
- 后台任务优雅关闭
- 等待初始化完成
- 协程间条件同步

---

### 2. `asyncio.get_running_loop()` —— 获取当前事件循环

#### ✅ 是什么？
- 返回**当前协程正在运行的事件循环对象**
- 必须在 `async def` 函数中调用（否则抛 `RuntimeError`）
- 在 `asyncio.run()` 内部，它返回的就是 `run()` 创建的那个 loop

#### 🔍 为什么需要它？
- `loop.run_in_executor()` 是 loop 的方法，必须先拿到 loop 对象
- 避免使用全局 `asyncio.get_event_loop()`（已不推荐）

> 📌 注意：**事件循环运行在主线程**，所有协程都在这个线程中交替执行（单线程并发）

---

### 3. `loop.run_in_executor()` —— 将阻塞任务交给线程池

#### ✅ 是什么？
- 将一个**普通同步函数**提交到**线程池**执行
- 返回一个 **awaitable 对象**，可在协程中 `await`
- 默认使用 `concurrent.futures.ThreadPoolExecutor`

#### 🔧 语法
```python
result = await loop.run_in_executor(executor, func, *args)
```
- `executor=None` → 使用默认线程池（大小为 CPU 核数 × 5）
- `func` 必须是**普通函数**（不能是协程）

#### ⚠️ 重要特性
| 特性 | 说明 |
|------|------|
| **不阻塞事件循环** | 主线程继续调度其他协程 |
| **在线程中执行** | `func` 运行在线程池的工作线程中 |
| **自动回调** | 执行完成后，结果自动返回给协程 |
| **异常传递** | 线程中抛出的异常会 re-raise 到协程中 |

---

## 二、综合 Demo：安全执行阻塞任务 + 优雅关闭

```python
import asyncio
import time
import threading
from datetime import datetime

# 模拟一个耗时的阻塞操作（如文件处理、数据库查询、gc.collect等）
def blocking_task(task_id: int) -> str:
    #这是一个普通同步函数，会阻塞调用线程
    thread_name = threading.current_thread().name
    print(f"[{datetime.now()}] 任务 {task_id} 开始执行（线程: {thread_name}）")
    
    # 模拟耗时操作（CPU 或 I/O 阻塞）
    time.sleep(2)
    
    result = f"任务 {task_id} 完成"
    print(f"[{datetime.now()}] {result}（线程: {thread_name}）")
    return result


class SafeWorkerManager:
    #安全的后台任务管理器：支持启动、停止、执行阻塞任务

    def __init__(self):
        self._task: asyncio.Task | None = None
        self._stop_event = asyncio.Event()  # ← 用于通知任务退出
        self._counter = 0

    async def start(self):
        #启动后台工作循环"
        if self._task is not None:
            print("⚠️ 工作管理器已在运行")
            return
        
        self._stop_event.clear()
        self._task = asyncio.create_task(self._work_loop())
        print("✅ 后台工作管理器已启动")

    async def stop(self):
        #优雅停止后台任务
        if self._task is None:
            return
        
        print("🛑 请求停止后台任务...")
        self._stop_event.set()  # ← 发送停止信号！

        if not self._task.done():
            try:
                await self._task
            except asyncio.CancelledError:
                pass
        self._task = None
        print("⏹️ 后台任务已停止")

    async def _work_loop(self):
        #主工作循环：每5秒执行一次阻塞任务
        try:
            while not self._stop_event.is_set():
                # 等待5秒，但能被 stop_event 立即中断
                try:
                    await asyncio.wait_for(
                        self._stop_event.wait(), 
                        timeout=5.0
                    )
                    break  # 收到停止信号，退出
                except asyncio.TimeoutError:
                    pass  # 超时，继续执行任务

                self._counter += 1
                task_id = self._counter
                
                # 👇 关键：获取当前事件循环
                loop = asyncio.get_running_loop()
                
                # 👇 关键：将阻塞任务交给线程池执行
                try:
                    result = await loop.run_in_executor(
                        None,           # 使用默认线程池
                        blocking_task,  # 要执行的函数
                        task_id         # 函数参数
                    )
                    print(f"📬 主协程收到结果: {result}")
                except Exception as e:
                    print(f"❌ 执行任务 {task_id} 时出错: {e}")

        except asyncio.CancelledError:
            print("🌀 工作循环被取消")
            raise
        finally:
            print("🔚 工作循环结束")


# ========================
# 主程序入口
# ========================
async def main():
    manager = SafeWorkerManager()
    
    # 启动后台任务
    await manager.start()
    
    # 让程序运行12秒
    await asyncio.sleep(12)
    
    # 停止任务
    await manager.stop()

    print("👋 主程序结束")


if __name__ == "__main__":
    print(f"主线程: {threading.current_thread().name}")
    asyncio.run(main())
```

---

## 三、Demo 输出示例与环节解析

### 🖨️ 典型输出：
```
主线程: MainThread
✅ 后台工作管理器已启动
[2024-06-01 10:00:00.123456] 任务 1 开始执行（线程: ThreadPoolExecutor-0_0）
[2024-06-01 10:00:02.123456] 任务 1 完成（线程: ThreadPoolExecutor-0_0）
📬 主协程收到结果: 任务 1 完成
[2024-06-01 10:00:05.123456] 任务 2 开始执行（线程: ThreadPoolExecutor-0_1）
[2024-06-01 10:00:07.123456] 任务 2 完成（线程: ThreadPoolExecutor-0_1）
📬 主协程收到结果: 任务 2 完成
[2024-06-01 10:00:10.123456] 任务 3 开始执行（线程: ThreadPoolExecutor-0_2）
🛑 请求停止后台任务...
⏹️ 后台任务已停止
🔚 工作循环结束
👋 主程序结束
```

---

## 四、各环节作用详解

| 代码环节 | 作用说明 |
|--------|--------|
| `self._stop_event = asyncio.Event()` | 创建一个异步事件，用于跨协程通信 |
| `await self._stop_event.wait()` | 挂起协程，等待停止信号（不消耗 CPU） |
| `asyncio.wait_for(..., timeout=5)` | 实现“带超时的等待”：要么5秒后执行任务，要么立即响应停止 |
| `loop = asyncio.get_running_loop()` | 获取当前事件循环对象（必须在 async 函数中调用） |
| `loop.run_in_executor(None, blocking_task, ...)` | **关键！** 将阻塞函数 `blocking_task` 提交到线程池执行，避免卡住事件循环 |
| `await ... run_in_executor(...)` | 协程挂起，等待线程池任务完成，完成后自动恢复 |
| `self._stop_event.set()` | 在 `stop()` 中发送信号，立即唤醒 `wait()`，实现毫秒级响应停止 |

---

## 五、关键设计思想总结

| 设计点 | 为什么重要 |
|-------|----------|
| **用 `Event` 控制生命周期** | 比 `while True + sleep` 更高效、响应更快 |
| **阻塞操作放线程池** | 保证事件循环不被卡住，维持高并发能力 |
| **在协程内获取 loop** | 避免使用过时的 `get_event_loop()`，兼容性更好 |
| **异常传递机制** | 线程中的错误能自动抛到协程中，便于统一处理 |
| **优雅关闭** | 通过 `CancelledError` 和 `finally` 确保资源清理 |

---

## 六、常见误区提醒

| 误区 | 正确做法 |
|------|--------|
| 在协程中直接调用 `time.sleep()` | ❌ 会阻塞整个事件循环 → ✅ 用 `asyncio.sleep()` |
| 在协程中直接调用 `blocking_task()` | ❌ 会阻塞事件循环 → ✅ 用 `run_in_executor` |
| 在模块顶层创建 `asyncio.Lock/Event`（Python < 3.10） | ❌ 可能绑定错误 loop → ✅ 在 `async def` 内创建 |
| 用 `threading.Lock` 保护协程共享变量 | ❌ 无法防止协程并发 → ✅ 用 `asyncio.Lock` |

---

## ✅ 结论

- `asyncio.Event`：协程间的“信号灯”
- `get_running_loop()`：获取当前事件循环的**标准方式**
- `run_in_executor()`：**连接异步世界与阻塞世界的桥梁**

这三者组合，是构建 **高性能、可维护、安全的异步应用** 的基石。你的 `GlobalGCManager` 正是这一模式的优秀实践！

"""