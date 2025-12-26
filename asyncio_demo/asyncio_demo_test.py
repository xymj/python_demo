import asyncio

# asyncio 是 Python 标准库中的一个模块，主要用于编写单线程并发代码，采用协程、异步 I/O 和事件循环机制。它的设计目的是处理 I/O 绑定的任务，如网络请求、文件读写等操作，这些操作往往需要等待外部资源的响应，而在等待期间，程序的主线程通常是空闲的。asyncio 允许程序员利用这段时间去执行其他任务，从而显著提升程序的整体性能和响应速度。
#
# 以下是 asyncio 的几个关键概念和作用：
#
# 协程（Coroutine）：这是 asyncio 的核心概念之一，是一种比线程更轻量级的并发模型。协程允许在单个线程内切换执行多个任务，通过 async def 定义协程函数，使用 await 关键字挂起当前协程，直到某个异步操作完成后再恢复执行。
#
# 事件循环（Event Loop）：事件循环是 asyncio 的调度中心，负责管理协程的执行顺序和时间。所有的协程都在事件循环中注册，事件循环会根据协程的状态（如是否正在等待 I/O 操作）决定何时唤醒和执行哪个协程。
#
# 异步 I/O（Asynchronous I/O）：asyncio 提供了一系列非阻塞的 I/O 接口，这意味着在进行 I/O 操作时，协程不会被阻塞，而是会被挂起到事件循环中，让出 CPU 时间片给其他协程执行。
#
# Future 和 Task：Future 是一个表示尚未完成但最终会有结果的对象，它可以被附加回调函数以便在完成时执行某些操作。Task 是 Future 的子类，代表一个正在执行的协程，可以被取消、暂停或继续执行。
async def hello_world():
    print("Hello")
    await asyncio.sleep(1)  # 模拟耗时操作
    print("World")

async def main():
    print("main start")
    task = asyncio.create_task(hello_world())  # 创建一个任务
    print("main")
    await task  # 等待任务完成
    print("main end")

asyncio.run(main())
