import asyncio

# 异步函数，模拟耗时操作
async def slow_operation(id):
    print(f'Starting operation {id}')
    await asyncio.sleep(1)
    print(f'Finished operation {id}')
    return f'Result of operation {id}'

# 使用asyncio.create_task创建任务
async def create_and_run_tasks():
    tasks = []
    count = {}
    for i in range(5):  # 创建5个任务
        task = asyncio.create_task(slow_operation(i), name=f'Task {count.get(i,0)}')
        tasks.append(task)
        count[i] = count.get(i,0) + 1

    # 使用asyncio.gather等待所有任务完成，并获取结果
    results = await asyncio.gather(*tasks)
    return results

# 主函数
async def main():
    results = await create_and_run_tasks()
    print(results)

# 运行主函数
asyncio.run(main())
