import gc
from time import sleep


class MyClazz:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __del__(self):
        print(f"MyClazz with a={self.a}, b={self.b} is being deleted")

a = MyClazz(1, 2)
b = MyClazz(3, 4)
a.ref = b
b.ref = a

stats = gc.get_stats()
print("gc stats before deletion:", stats)
objects = gc.get_objects()
print("Number of tracked objects before deletion:", len(objects))
count = gc.get_count()
print("gc count before deletion:", count)
f_count = gc.get_freeze_count()
print("gc freeze count before deletion:", f_count)
threshold = gc.get_threshold()
print("gc threshold before deletion:", threshold)
referents = gc.get_referents()
print("gc referents before deletion:", referents)
referrers = gc.get_referrers()
print("gc referrers before deletion:", referrers)
debug = gc.get_debug()
print("gc debug before deletion:", debug)

print("删除前，a引用计数：", gc.get_referrers(a).__len__())  # 只作示意
print("删除前，b引用计数：", gc.get_referrers(b).__len__())  # 只作示意
del a
del b
# print("删除后，a引用计数：", gc.get_referrers(a).__len__())  # 只作示意
# print("删除后，b引用计数：", gc.get_referrers(b).__len__())  # 只作示意

stats = gc.get_stats()
print("gc stats after deletion:", stats)
objects = gc.get_objects()
print("Number of tracked objects after deletion:", len(objects))
count = gc.get_count()
print("gc count after deletion:", count)
f_count = gc.get_freeze_count()
print("gc freeze count after deletion:", f_count)
threshold = gc.get_threshold()
print("gc threshold after deletion:", threshold)
print("gc referents after deletion:", gc.get_referents())
print("gc referrers after deletion:", gc.get_referrers())
debug = gc.get_debug()
print("gc debug after deletion:", debug)


collect = gc.collect()
print("gc collect count deletion:", collect)
if gc.garbage:
    print("Uncollectable objects:", gc.garbage)
else:
    print("No uncollectable objects.")

sleep(1)  # 等待 __del__ 方法执行
print("gc stats after gc collect deletion:", gc.get_stats())
print("Number of tracked objects after gc collect deletion:", len(gc.get_objects()))
print("gc count after gc collect deletion:", gc.get_count())
print("gc freeze after gc collect deletion:", gc.get_freeze_count())
print("gc referents after gc collect deletion:", gc.get_referrers())
print("gc referrers after gc collect deletion:", gc.get_referrers())
print("gc debug after gc collect deletion:", gc.get_debug())




class Node:
    def __init__(self, name):
        self.name = name
        print(f"Node {self.name} created")

    def __del__(self):
        print(f"Node {self.name} DELETED (回收)")

# 创建循环引用
a = Node("A")
b = Node("B")
a.ref = b
b.ref = a

print("=== 删除引用前 ===")
del a, b  # 引用计数不为0，不会立即回收

print("=== 调用 gc.collect() 前 ===")
collected = gc.collect()
print(f"=== gc.collect() 回收了 {collected} 个对象 ===")


import gc
import weakref

class Node2:
    def __init__(self, name):
        self.name = name

# 创建对象并保留弱引用
a = Node2("A")
b = Node2("B")
a.ref = b
b.ref = a

# 创建弱引用（不增加引用计数）
w_a = weakref.ref(a)
w_b = weakref.ref(b)

print("删除前:", w_a() is not None, w_b() is not None)  # True True

del a, b  # 删除强引用

print("删除后（gc前）:", w_a() is not None, w_b() is not None)  # True True（因循环引用）

collected = gc.collect()
print(f"gc.collect() 回收了 {collected} 个对象")

print("gc后:", w_a() is not None, w_b() is not None)  # False False → 对象已被回收！




"""
在 Python 中，`import gc` 是导入 **垃圾回收（Garbage Collection）模块**。虽然 Python 有自动内存管理机制（主要是引用计数），但 `gc` 模块提供了对**循环引用垃圾回收器**的控制和监控能力。

---

## 一、为什么需要 `gc`？Python 不是自动管理内存吗？

### ✅ Python 的内存管理机制包含两部分：

1. **引用计数（Reference Counting）**（主要机制）
   - 每个对象都有一个引用计数
   - 当引用计数变为 0 时，对象立即被销毁并释放内存
   - **优点**：实时、高效
   - **缺点**：无法处理**循环引用**

2. **循环垃圾回收器（Cycle Detector）**（由 `gc` 模块实现）
   - 专门用于检测和清理**循环引用**导致的内存泄漏
   - 默认启用，周期性运行

---

### 🔁 什么是“循环引用”？

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.parent = None
        self.children = []

# 创建循环引用
a = Node(1)
b = Node(2)
a.children.append(b)
b.parent = a   # b 引用 a，a 也间接引用 b → 形成循环

del a
del b
# 此时：a 和 b 的引用计数都不为 0（互相引用），但程序已无法访问它们！
# → 引用计数无法回收，必须靠 gc 模块检测并清理
```

如果没有 `gc`，这类对象会**永远驻留在内存中**，造成内存泄漏。

---

## 二、`gc` 模块的主要功能

| 功能 | 方法 | 说明 |
|------|------|------|
| 手动触发回收 | `gc.collect()` | 立即运行垃圾回收 |
| 获取回收统计 | `gc.get_stats()` | 查看各代回收次数、对象数量等 |
| 控制自动回收 | `gc.disable()`, `gc.enable()` | 开启/关闭自动 gc |
| 查看可回收对象 | `gc.get_objects()` | 返回所有被跟踪的对象列表 |
| 设置回收阈值 | `gc.set_threshold(t0, t1, t2)` | 控制何时触发回收 |

---

## 三、详细使用示例

### 示例 1：手动触发垃圾回收

```python
import gc

class MyClass:
    def __del__(self):
        print("MyClass instance deleted")

# 创建循环引用
a = MyClass()
b = MyClass()
a.ref = b
b.ref = a

print("删除前，引用计数：", gc.get_referrers(a).__len__())  # 只作示意

del a, b  # 引用计数不为 0，对象未被销毁

print("调用 gc.collect() 前")
gc.collect()  # 手动触发回收
print("调用 gc.collect() 后")
# 输出：
# 调用 gc.collect() 前
# MyClass instance deleted
# MyClass instance deleted
# 调用 gc.collect() 后
```

> 💡 注意：`__del__` 的调用时机不确定，但在 `gc.collect()` 后通常会被触发。

---

### 示例 2：查看垃圾回收统计信息

```python
import gc

print(gc.get_stats())
# 输出类似：
# [{'collections': 15, 'collected': 120, 'uncollectable': 0},
#  {'collections': 2, 'collected': 45, 'uncollectable': 0},
#  {'collections': 1, 'collected': 10, 'uncollectable': 0}]

# 三个字典分别对应 generation 0, 1, 2 的统计
# - collections: 触发回收的次数
# - collected: 回收的对象数量
# - uncollectable: 无法回收的对象（如含 __del__ 的循环引用）
```

---

### 示例 3：临时禁用 GC（性能优化场景）

某些高性能场景（如游戏帧处理、科学计算），频繁的 GC 可能造成卡顿。可以**临时关闭 GC**：

```python
import gc

# 关闭自动垃圾回收
gc.disable()

# 执行大量对象创建/销毁操作
data = [list(range(1000)) for _ in range(1000)]

# 手动清理一次
gc.collect()

# 重新启用自动回收
gc.enable()
```

> ⚠️ 注意：长时间禁用 GC 可能导致内存暴涨！

---

### 示例 4：调整 GC 阈值（优化触发频率）

Python 使用**分代回收（Generational GC）**：
- 新对象放在第 0 代
- 存活过一次回收后升到第 1 代，再存活升到第 2 代
- 第 0 代最频繁回收，第 2 代最少

默认阈值（可通过 `gc.get_threshold()` 查看）通常是 `(700, 10, 10)`。

```python
import gc

print("默认阈值:", gc.get_threshold())  # (700, 10, 10)

# 如果你的程序创建大量短命对象，可降低阈值让回收更频繁
gc.set_threshold(500, 5, 5)

# 或者如果对象大多长寿，可提高阈值减少 GC 开销
gc.set_threshold(2000, 20, 20)
```

---

### 示例 5：查找潜在的循环引用（调试内存泄漏）

```python
import gc

# 创建一些对象
objs = []
for i in range(100):
    obj = {'id': i}
    obj['self'] = obj  # 自引用（简单循环）
    objs.append(obj)

del objs  # 删除列表，但每个 dict 仍有自引用

# 查看当前被 gc 跟踪的对象
all_objs = gc.get_objects()
print(f"当前被跟踪的对象数量: {len(all_objs)}")

# 手动回收
collected = gc.collect()
print(f"本次回收了 {collected} 个对象")
```

---

## 四、常见误区

### ❌ 误区 1：`del obj` 会立即释放内存
→ 不一定！只有当引用计数为 0 **且无循环引用**时才会立即释放。否则要等 `gc` 回收。

### ❌ 误区 2：不需要关心 `gc`，Python 会处理一切
→ 在长期运行的服务（如 Web 服务器）中，循环引用可能导致**缓慢内存增长**，需监控 `gc.get_stats()`。

### ❌ 误区 3：频繁调用 `gc.collect()` 能优化性能
→ 相反！它会强制遍历大量对象，**非常耗时**。应依赖自动 GC，除非有明确理由。

---

## 五、何时需要显式使用 `gc`？

| 场景 | 建议 |
|------|------|
| 调试内存泄漏 | 用 `gc.get_objects()` + `gc.collect()` 分析 |
| 高性能关键路径 | 临时 `gc.disable()`，结束后 `gc.collect()` + `gc.enable()` |
| 长期运行服务 | 定期检查 `gc.get_stats()`，观察 `uncollectable` 是否增长 |
| 使用 C 扩展或 `__del__` | 注意可能阻止 gc 回收（旧版 Python 中） |

---

## 总结

| 关键点 | 说明 |
|--------|------|
| `import gc` | 导入垃圾回收控制模块 |
| 主要作用 | 处理**循环引用**导致的内存无法释放问题 |
| 核心机制 | 分代回收（Generation 0/1/2） |
| 常用方法 | `gc.collect()`, `gc.disable()/enable()`, `gc.get_stats()` |
| 最佳实践 | 一般无需干预；仅在调试、性能优化或内存泄漏时使用 |

> 📌 **记住**：Python 的 GC 是“兜底机制”，引用计数才是主力。合理设计代码（避免不必要的循环引用）比依赖 `gc` 更重要！

"""