# asyncio.Lock() 是 Python 的 asyncio 库中用于管理异步并发控制的一种机制。在异步编程中，尤其是在协程和任务同时运行的环境中，Lock 对象提供了互斥锁的行为，确保在同一时刻只有一个协程可以访问某些资源或执行某段代码，从而避免竞态条件（race conditions）和数据不一致性的问题。
#
# 主要功能：
# 同步访问临界区：asyncio.Lock() 可以保护临界区，即一段代码或资源，确保任何时候只有一条协程能够进入该区域。这对于共享资源的访问控制至关重要，比如文件操作、数据库连接或是内存中的数据结构。
#
# 异步上下文管理器：你可以使用 async with lock: 结构来自动获取和释放 Lock。这种方式确保了即使在异常发生时，锁也能正确地被释放，避免死锁的情况。
#
# 等待机制：当一个协程试图获取已经被占用的 Lock 时，它会被挂起并等待直到锁可用。一旦锁被释放，等待队列中的第一个协程将获得锁并继续执行。


import asyncio


async def worker(lock, name):
    async with lock:
        print(f"{name} is working...")
        await asyncio.sleep(1)
        print(f"{name} finished.")

async def worker2(lock, name):
    # async with lock:
        print(f"{name} is working...")
        await asyncio.sleep(1)
        print(f"{name} finished.")

async def main():
    lock = asyncio.Lock()

    tasks = [
        worker(lock, "Worker A"),
        worker(lock, "Worker B"),
        worker2(lock, "Worker2 A"),
        worker2(lock, "Worker2 B")
    ]

    await asyncio.gather(*tasks)


asyncio.run(main())
