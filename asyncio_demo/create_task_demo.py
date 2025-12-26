# asyncio.create_task()是Python的异步I/O框架asyncio中用于创建和启动一个新的协程任务的方法。在异步编程中，asyncio.create_task()允许你将一个协程包装成一个Task对象，并立即安排它在事件循环中运行。这对于并发执行多个异步操作非常有用。
#
# 关键特性
# 非阻塞调度：create_task不会等待协程完成就立即返回，这意味着控制流会立刻回到调用者那里，而协程将在未来的某个时间点由事件循环调度执行。
#
# 错误处理：如果协程抛出了异常，这个异常会被封装在Task对象中。可以通过task.exception()来检索异常，或者在await task时捕获异常。
#
# 取消任务：你可以通过调用task.cancel()来请求取消任务。这会导致协程内部抛出asyncio.CancelledError异常，除非协程本身处理了这个异常。
#
# 任务状态：Task对象提供了多种方法来查询任务的状态，如done(), cancelled(), 和 running()等。
#
# 总的来说，asyncio.create_task()是管理异步任务的关键工具，它使得编写复杂的异步程序变得更加容易和直观。



# 在Python中，raise语句用于引发（或抛出）一个异常。这是程序员主动触发异常机制的方式，通常用于以下几个场景：
#
# 错误处理：当程序检测到某种错误条件时，可以使用raise来抛出一个异常，表明发生了错误。这可以让调用者知道发生了什么问题，并采取适当的措施，如记录错误、通知用户或优雅地终止程序。
#
# 自定义异常：除了内置的异常类型外，你还可以定义自己的异常类，并使用raise来抛出这些自定义异常。这有助于更精确地表示程序中出现的不同类型的错误情况。
#
# 协议强制：在设计API或框架时，raise可以用来强制执行一些约定或限制。例如，如果一个函数只接受正数参数，可以在函数体内检查参数值，并在不满足条件时抛出异常。

import asyncio


async def my_coroutine():
    print("Starting coroutine")
    await asyncio.sleep(1)
    print("Coroutine finished")


async def main():
    task = asyncio.create_task(my_coroutine())

    # 主任务也可以执行其他异步操作
    await asyncio.sleep(0.5)
    print("Main task continues...")

    # 等待my_coroutine完成
    await task


asyncio.run(main())





# asyncio.create_task和asyncio.gather都可以用于实现异步任务的并发执行，但它们的用途和方式略有不同。asyncio.create_task用于创建并立即启动一个单独的异步任务，而asyncio.gather则用于同时启动并等待多个异步任务完成。
# 定义第一个异步函数
async def async_function_1(index: int):
    print(f'Start Function {index}')
    await asyncio.sleep(2)
    print(f'Finish Function {index}')
    return f"async_function_1({index})"

async def create_and_run_tasks():
    tasks = []
    count = {}
    for i in range(5):
        task = asyncio.create_task(async_function_1(i), name=f"run task count: {count.get(i, 100)}")
        tasks.append(task)
        count[i] = count.get(i, 0) + 1

    completed_tasks = await asyncio.gather(*tasks, return_exceptions=True)
    vertices = []
    for i, result in enumerate(completed_tasks):
        task_name = tasks[i].get_name()
        print(f"{task_name}: {result}")
        if isinstance(result, Exception):
            print(f"Task {task_name} failed with exception: {result}")
            # Cancel all remaining tasks
            for t in tasks[i + 1:]:
                t.cancel()
            raise result
        elif isinstance(result, str):
            vertices.append(result)
        else:
            raise ValueError(f"Invalid result from task {task_name}: {result}")

    [print(r) for r in vertices]
    print("Completed tasks:")
    return completed_tasks
# 主函数
async def main2():
    results = await create_and_run_tasks()
    print(results)

# 运行主函数
# asyncio.run(create_and_run_tasks)
asyncio.run(main2())
