

# def divideKro():
#     try:
#         num = int(input("Enter a number: "))
#         result = 10 / num
#         if num < 0:
#             raise ValueError("Negative number is not allowed")
#     except Exception as e:
#         print("An error in exception occurred: ", e)
#     else:
#         print("ELSE => Result is: ", result)
#     finally:
#         print("This is finally block")

# divideKro()

####
# API - Jason placeholder

import asyncio
import httpx

async def main():
    try:
        url = "https://jsonplaceholder.typicode.com/posts/1"
        #url = "https://jsonplaceholder.typicode.com/pos/1" #raise error
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            response.raise_for_status()   # Raise an exception for non-2xx responses
            data = response.json()
            print(data)

    except Exception as e:
        print("An error occurred: ", e)

asyncio.run(main())

# pillars of oop, Decorators in class ,dunder in class, dunder methods, sync async in python 
# called the fake api