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

# 在 asyncio 中，协程通常不直接返回结果，而是通过特殊类型的对象如 Future 或 Task 来间接传达结果。这是因为协程的执行是非连续的，可能会因等待 I/O 操作或其他协程而中断，所以不能像同步函数那样直接返回值。然而，你仍然可以获取协程的结果，以下是一些常用的方法：
async def hello_world():
    print("Hello")
    await asyncio.sleep(1)  # 模拟耗时操作
    print("World")
    return "hello"

async def main():
    print("main start")
    task = asyncio.create_task(hello_world())  # 创建一个任务
    print("main")
    await task  # 等待任务完成
    result = task.result()
    print(f"main result: {result}")
    print("main end")

asyncio.run(main())


# 最常见的方式是在另一个协程中使用 await 关键字来等待协程完成并获取其结果
async def get_result():
    return 42
async def main2():
    result = await get_result()
    print(result)

asyncio.run(main2())

# 如果你有一个 Future 或 Task 对象，你可以调用其 .result() 方法来获取结果。需要注意的是，只有当协程已完成时才能安全地调用此方法，否则会引发异常。
async def get_result3():
    return 42

async def main3():
    task = asyncio.create_task(get_result3())
    await task  # 等待任务完成
    result = task.result()
    print(result)

asyncio.run(main3())

# 如果你有一组协程需要同时运行并获取所有结果，可以使用 asyncio.as_completed 函数。这个函数返回一个可迭代对象，其中包含了所有协程对应的 Future 对象，按照它们完成的顺序。你可以遍历这个可迭代对象并使用 .result() 方法获取结果。
async def get_result4(i):
    await asyncio.sleep(1)
    return i * 2

async def main4():
    tasks = [get_result4(i) for i in range(3)]
    for future in asyncio.as_completed(tasks):
        result = await future
        print(result)

asyncio.run(main4())

# asyncio.gather 函数可以用来并发运行多个协程，并等待所有协程完成。它返回一个列表，其中包含了各个协程的结果，顺序与传入的协程列表相同。
async def get_result5(i):
    await asyncio.sleep(1)
    return i * 2

async def main5():
    results = await asyncio.gather(*(get_result5(i) for i in range(3)))
    print(results)

asyncio.run(main5())