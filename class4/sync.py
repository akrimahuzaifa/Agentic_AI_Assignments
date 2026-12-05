#syncronous, asynchronous, and multithreading

import time

# def task1():
#     print("Task 1 is started")
#     time.sleep(2)
#     print("Task 1 is completed")

# def task2():
#     print("Task 2 is started")
#     time.sleep(2)
#     print("Task 2 is completed")

# task1()
# task2()


import asyncio

async def task1():
    print("Task 1 is started")
    await asyncio.sleep(2)
    print("Task 1 is completed")

async def task2():
    print("Task 2 is started")
    await asyncio.sleep(2)
    print("Task 2 is completed")

async def main():
    # await task1()
    # await task2()
    await asyncio.gather(task1(), task2())

asyncio.run(main())