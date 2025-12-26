# iscoroutinefunction是Python的inspect模块中的一个函数，用于检查一个给定的对象是否是一个协程函数（coroutine function）。
#   协程函数是一种特殊的异步函数，它使用async def关键字定义，并且可以使用await关键字挂起自身的执行，等待其他协程或异步操作完成后再继续执行。
#
# iscoroutinefunction函数接收一个参数，即你要检查的函数对象，如果这个函数是一个协程函数，它会返回True，否则返回False。


import asyncio
import inspect

# 定义一个普通的同步函数
def regular_function():
    print('This is a regular synchronous function')

# 定义一个协程函数
async def coroutine_function():
    print('This is an asynchronous coroutine function')
    await asyncio.sleep(1)

# 检查两个函数
print(inspect.iscoroutinefunction(regular_function))  # 输出: False
print(inspect.iscoroutinefunction(coroutine_function))  # 输出: True
