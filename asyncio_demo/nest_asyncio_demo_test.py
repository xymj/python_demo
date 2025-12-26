# nest_asyncio 包主要解决的是Jupyter Notebook、JupyterLab和其他基于事件循环的交互式环境中的异步编程问题。在这些环境中，默认的 asyncio 事件循环可能无法正确工作，尤其是当你试图嵌套运行多个事件循环时。这是因为 Jupyter Notebook 自身就运行在一个事件循环上，而 asyncio 的默认行为是在同一线程中只运行一个事件循环。
#
# 主要作用：
# 允许嵌套事件循环：nest_asyncio 允许你在已经运行了一个事件循环的环境中（如 Jupyter Notebook 内部）再次运行新的 asyncio 事件循环，这对于需要在 Notebook 中执行长时间运行的异步任务特别有用。
#
# 简化异步代码的测试：在单元测试中，有时也需要运行 asyncio 的事件循环。nest_asyncio 可以让你更轻松地在测试环境中控制和运行事件循环。
#
# 使用场景：
# 在 Jupyter Notebook 或其他 IPython 环境中运行 asyncio 异步代码。
# 当你需要在同一个 Python 进程中并发运行多个不同的 asyncio 事件循环时。
# 在单元测试中，为了测试异步代码的行为，需要手动控制事件循环的运行。


import asyncio
import nest_asyncio

nest_asyncio.apply()

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    task1 = asyncio.create_task(say_after(1, 'hello'))
    task2 = asyncio.create_task(say_after(2, 'world'))

    await task1
    await task2

asyncio.run(main())


# 在这个例子中，即使我们在 Jupyter Notebook 中运行这段代码，say_after 协程也能正确地延迟执行并按预期打印结果，这归功于 nest_asyncio 的能力，它允许我们在已有的事件循环中嵌套运行新的事件循环。

#