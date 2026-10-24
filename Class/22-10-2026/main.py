# Практичне завдання 1
# Створіть корутину, яка повертає назву курсу, і запустіть її через asyncio.run().
# import asyncio

# async def Name():
#     await asyncio.sleep(1)
#     return "Asyncio"

# course = asyncio.run(Name())
# print(f'{course}')


# Практичне завдання 2
# Напишіть async def cube(n) і отримайте куб числа 4.
# import asyncio  

# async def cude(number):
#     await asyncio.sleep(0)
#     return number ** 3

# result = asyncio.run(cude(4))
# print(result)


# Практичне завдання 3
# Створіть корутину wait_and_double(n), яка очікує 0.1 секунди й повертає n*2.
# import asyncio

# async def double(num):
#     await asyncio.sleep(0)
#     return num * 2

# result = asyncio.run(double(5))
# print(result) 

# Практичне завдання 8
# Створіть дві Task і дочекайтеся їхніх результатів.
# import asyncio


# async def square(n):
#     await asyncio.sleep(1)
#     return n ** 2


# async def greet(name):
#     await asyncio.sleep(2)
#     return f"Привіт, {name}!"


# async def main():
#     task1 = asyncio.create_task(square(7))
#     task2 = asyncio.create_task(greet("Ol"))
#     result1 = await task1
#     result2 = await task2

#     print(f"{result1}")
#     print(f"{result2}")


# asyncio.run(main())

# Завдання після блоку 1 — списки та масиви
# Створіть два списки [3, 6, 9] та [1, 2, 3]. Порівняйте операції +, * 3 для списків і для ndarray. 
# Напишіть власну функцію, яка поелементно додає два списки без NumPy, і порівняйте результат.
import numpy as np
 
 
def add_lists(a, b):
    if len(a) != len(b):
        raise ValueError("Списки мають бути однакової довжини")
    return [x + y for x, y in zip(a, b)]
 
 
list_a = [3, 6, 9]
list_b = [1, 2, 3]
 
arr_a = np.array(list_a)
arr_b = np.array(list_b)
 
print("Вихідні дані")
print(f"list_a = {list_a}, list_b = {list_b}")
print(f"arr_a  = {arr_a}, arr_b  = {arr_b}")
           
print("\nОперація +")
print(f"списки:  {list_a + list_b}")
print(f"ndarray: {arr_a + arr_b}")
 
print("\nОперація * 3")
print(f"список:  {list_a * 3}")
print(f"ndarray: {arr_a * 3}")
 
print("\nВласна функція add_lists (без NumPy)")
custom = add_lists(list_a, list_b)
print(f"add_lists: {custom}")
print(f"ndarray +: {(arr_a + arr_b).tolist()}")
print(f"Результати збігаються: {custom == (arr_a + arr_b).tolist()}")
 
