# import time
#
#
# def timing_decorator(func):
#     # Создайте декоратор, который измеряет время выполнения функции
#     # и выводит: "Function {название} executed in {время:.3f} seconds"
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         elapsed = time.time() - start
#         print(f" Function {func.__name__} executed in  {elapsed:.3f} seconds")
#         return result
#     return wrapper
#
#
# @timing_decorator
# def calculate_sum():
#     return sum(range(1_000_000))
#
#
# # Вызов функции
# result = calculate_sum()
# print(f"Result: {result}")
#
# name= input("Enter your name: ").title()

x = 0
while x < 5:
    if x == 2:
        continue
    x += 1
    print(x)
