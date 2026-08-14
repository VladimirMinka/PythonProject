# print("4", "8", "15", "16", "23", "43", sep=" ")
# print("Я", end=" ")
# print("Учу", end=" ")
# print("Python")
# from calendar import month
# from readline import set_pre_input_hook
import math

# name = input('введи имя друга 1:')
# name2 = input('введи имя друга 2:')
# name3 = input('введи имя друга 3:')
# print("Мои друзья: ", end=" ")

# print(name + ",", name2, "и", name3 + ".", sep = " ")
# names = 'alina'
# print(names * 3)
# print("Привет" + "," + "мир!")
# nums = [1,3.0,5,99,"Gleb"]
# nums.append(11)
# print(nums)
#
# colors = ('белый','черный','красный')
# print(colors)
#
# students_nam = {"name1":"Сергей","name2":"Илья","names3":"Илья"}
# print(students_nam)
# uniq_nums = {1,2,3,4,4,5,5}
# print(uniq_nums)

# month =('январь','февраль','vfhn')
# print(month)
# fs1 =frozenset([1,2,3,4,5])

# complexNumber = 1+2j
# print(complexNumber)
#
# x = 42
# print(type(x))

# age = 20
# if age >= 20:
#     print("Вы совершеннолетний")

# print(6 / 2)
# print(6 // 2)
# print(7 % 2)

# age = 20
# is_passport = True
# if age >=20  and is_passport :
#     print('Доступ разрешен')

# is_admin = False
# is_moderator = True
# if is_admin  or is_moderator:
#     print("Доступ к панели модерации есть")
# else:
#     print("Доступа нет")
# is_banned = False
# if not is_banned:
#     print("Пользователь не блокирован")
# else:
#     print("Пользователь  блокирован")

# temperature = 18
#
# if temperature < 0:
#     print("Холодно температура ниже нуля")
# if temperature == 0:
#     print("На нуле")
# if 0 < temperature <= 20:
#     print("Прохладно")
# if temperature > 20:
#     print("Тепло")
# var_1 = input()
# # var_2 = int(input())
# # print(f"Фильму {var_1} в 2024 году исполнится {2024 - var_2}")
# var_1 = int(input())
# var_2 = int(input())
# var_3 = int(input())
# print(
#     f"У пользователя в наличии {var_1} рублей, за них он может получить {int(var_1 / var_2)} долларов или {int(var_1 / var_3)} евро")
# world_1 = input()
# world_2 = input()
# if "Python" in world_1:
#     print(world_1)
# if "Python" in world_2:
#     print(world_2)

# num = float(input())
# if num % 2 == 0:
#     print(num // 4)
# else:
#     print(num * 3)

# num = int(input())
# if num < 18:
#     print("Рано")
# elif num >= 18 and num <=28:
#     print("Пора")
# elif num > 28:
#     print("Поздно")
# world_1 = input()
# world_2 = input()
# if "t" in world_1 or "w" in world_1:
#     print(world_1)
# if "t" in world_2 or "w" in world_2:
#     print(world_2)
# fruit = ['яблоко', 'банан']
# fruits = ['груша', 'персики']
# print(fruit + fruits)
# my_list = [5, 10, 15, 20]
# print(my_list[1:3])
# nums = [1,2,3,4]
# print(len(nums))
# worlds = input().split()
# del worlds[-2]
# print(worlds)
# worlds.insert(2, worlds[-2]) # 	['Матрица', 'Скала', 'Схватка', 'Бэтман', 'Схватка']
# worlds = input().split()
# world = [worlds[2]]
# world_2 = worlds + world
# print(world_2)

# worlds = input().split()
# worlds.insert(3, 'Титаник')
# print(worlds)
# numbers = [1, 2.5, 5, 7, 8, 3.9]
# integers = []
# for num_1 in numbers:
#     if num_1 == float:
#         integers.sort()
#         print(integers)
#
# for i in range(1, 11):
#     print(i * i)
# numbers = list(map(int, input().split()))
# sum_elements = 0
# for number in numbers:
#     sum_elements += number
# print(sum_elements)

# num = [1, 3, 5, 7, 9, 10, 12]
# for nums in num:
#     if nums % 2 == 0:
#         print(f"Четное число: {nums}")
#         break
#     else:
#         print(f"Нечетное число: {nums}")

# num = [5, 12, 0, 9, -3]
# for nums in num:
#     if nums < 0:
#         continue
#     else:
#         print(f"Обрабатыаю: {nums}")
# for  i in range(3): #внешний цикл
#        for j in range(2): #внутренний цикл
#              print(f"i = {i}, j ={j}")
# for i in  range(1,11):
#     if i % 2 ==0:
#         continue
#     print(i)
#
# current_number = 1
# total_sum = 0
#
# while total_sum <= 50:
#     total_sum += current_number
#     current_number += 1

# Поскольку current_number увеличивается после добавления,
# последнее добавленное число — это current_number - 1
# last_added = current_number - 1
#
# print("Итоговая сумма:", total_sum)
# print("Последнее добавленное число:", last_added)

# nums = [1, 2, 3, 4, 5]
# nums.sort()
# print(nums)
# nums.reverse()
# print(nums)
# # nums.insert(1, 100)
# print(nums)
# # for num in nums:
# #     print(num)
# for i in range(len(nums)):
#     print(i,nums[i])
# names = {"name": "Anna", "age": 20}
# print(len(names))
#
# text = "Hello"
# print(len(text))

# numbers = [-3, -2, -1, 0, 1, 2, 3]
# possitive_numbers = [n for n in numbers if n >= 0]
# print(possitive_numbers)
# squares = [x**2 for x in range(5)]
# print(squares)

# even = [x for x in range(10) if x % 2 == 0]
# print(even)
# numbers = [5, 8, 2, 4, 7]
# total = sum(numbers)
# print(total)
#
# worlds = ['банан', 'ананас', 'банан', 'малина', 'смородина']
# del_worlds = [x for x in worlds if x != 'банан']
# print(del_worlds)
#
# data = (["Анна", 25], ["Иван", 30])
# print(data[1][0])
# point = (4, 7)
# x,y = point
# print(x)
# print(y)
# a = (1, 2, 3)
# b = (4, 5)
# result = a + b
# print(result)
# c = a + b
# print(c)
#
# my_tuple = (10, 20, 30, 40)
# print(my_tuple[0])
# print(my_tuple[-1])

# word = 'программирование'
# uniq = set(word)
# print(uniq)
# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7}
# print(a.intersection(b))
# a = {'яблоко', 'банан', 'груша'}
# b = {'банан', 'киви', 'апельсин'}
# print(a.union(b))
# print(a.difference(b))

# person = dict(name='Анна', age=30, city="Moscow")
# print(person["city"])
#
# person["age"] = 45
# print(person)
#
# person["email"] = "test@gmail.com"
# print(person)
#
#
# del person["city"]
# print(person)
#
# for key in person:
#     print(key, person[key])
#
#
# for key,value in person.items():
#     print(key,value)

# person = {
#     "name":'Анна',
#     "contacts":{
#     "email":"anna@gmail.com",
#     "phone":"12345"}
# }
#
# print(person["contacts"]["email"])
# inventory = {
#     "яблоки": 10,
#     "бананы": 5,
#     "груши": 7
# }
# inventory["бананы"] += 3
# print(inventory["бананы"])

# numbers = list(map(int, input().split()))
# sum_elements = 0
# for number in numbers:
#     sum_elements += number
# print(sum_elements)

# students = ["Анна", "Борис", "Виктор"]
# grades = [5, 4, 3]
# str_list = dict(zip(students, grades))
# print(str_list)
# words = ["apple", "banana", "apple", "orange", "banana", "apple"]
# word_count = {}
# for word in words:
#     if word in word_count:
#         word_count[word] += 1  #увеличиваем  счетчик если слово уже есть
#     else:
#         word_count[word] = 1 # добавляем слово с начальным счетчиком 1
# print(word_count)
# person = {"name": "Anna", "age": 25}
# update = {"age": 32, "city": "Moscow"}
# person.update(update)
# print(person)
#
# numbers = [1,2,3,4,5]
# total = sum(numbers)
# print(total)
# numbers = [1, 2, 3, 4, 5, -2, -4, -9]
# non_negative = []
# for number in numbers:
#     if number > 0:
#         non_negative.append(number)
# print(non_negative)
# tuple_nums = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# numss = 3
# if numss in tuple_nums:
#     print(True)
# else:
#     print(False)
# tuple_1=(1,2,3,4,5)
# tuple_2 = (6,7,8,9,10)
# print(tuple_1+tuple_2)

# tuple_1=(1,2,3,4,5,1,2,3,4)
# my_set = set(tuple_1)
# print(my_set)
# my_set = {1, 2, 3, 4, 5}
# my_set2 = {1, 45, 33, 4, 5}
# # print(my_set.intersection(my_set2))
# list_1 = [1, 2, 3]
# list_2 = ["яблоко", "банан", "груша"]
# dist_1 = dict(zip(list_1, list_2))
# print(dist_1)

# person_1 = {"Anna","Oleg","Egor"}
# person_2 = {"Ilya","Nata","Vladimir"}
#
# person_1.update(person_2)
# print(person_1)
#

# def great(name):
#     print(name)
#
# great("Анна")
#
# def add(a, b):
#     return a + b
# result = add(1, 2)
# print(result)
# def get_name_and_age():
#     return "Анна", 25
# name, age = get_name_and_age()
# print(name)
# print(age)
# def diff(x, y):
#     return x - y
# res = diff(23, 1)
# print(res)
# def sum_all(*args):
#     return sum(args)
# print(sum_all(1,2,3,4))

# def print_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# print_info(name="Анна", age=30)

# films = input().split()
# for i, film in enumerate(films, start=0):
#     print(f"Индекс {i}: {film}")
# films = input().split()
# sum_elements = 0
# for element in films:
#     sum_elements += ord(element)
# print(f"Сумма элементов в списке:{sum_elements}")
# films = input().split()
# total = sum(len(film) for film in films)
# print(total)
#
# count = 0
# for i in range(1, 11, 1):
#     count = i * 7
#     print(count)
# numbers = list(map(int, input().split()))
# for i in range(0, len(numbers)):
#      if i % 2 != 0:
#         print(i)
# 1 2 3 4 5 6 7 8 9 10
# 20 30 40 50 60 70 80 90 100 110
# x = 5
# def change():
#     global x
#     x = 10
# change()
# print(x)
# f = lambda x: x + 1
# print(f(3))

# sum_func = lambda a,b:a+b
# print(sum_func(2,5))
#
# def add(a, b):
#     return a + b
# print(add(3, 5))
# def is_even(number):
#     if number % 2 == 0:
#         return True
#     else:
#         return False
# print(is_even(6))
# def power(x, exp=2):
#     return math.pow(x, exp)
# print(power(3,3))
# def max_of_three(a,b,c):
#     return max(a,b,c)
# print(max_of_three(12,23,3))
#
# def squares(numbers):
#     result = []
#     for num in numbers:
#         result.append(num ** 2)
#     return result
# print(squares([1,2,3]))

# fruits = ['банан', 'яблоко', 'груша', 'персик', 'малина']
# print(fruits[::-1])
# text = "Python"
# print(text[::-1])
# numbers = (10, 20, 30, 40)
# print(numbers[1:4])
# numbers = (10, 20, 30, 40)
# print(numbers[0:3])

# words=['a','b','c','d']
# print(words[-2:])
# letters = ['a', 'b', 'c', 'd', 'e', 'f']
# print(letters[::2])
# nums = [1,2,3,4]
# print(nums[::-1])
# data = [1,2,3,4,5]
# print(data[:-2])
# data = [0,1,2,3,4,5,6,7,8]
# print(data[1::3])
# nums = [10, 20, 30, 40, 50, 60]
# print(nums[::-2])
# text = "Python"
# print(text[::-1])
# text = "   Python is FUN"
# result = text.strip().lower()
# print(result)
# sentence = "Я люблю яблоки и  груши"
# # print(sentence.replace("яблоки","бананы"))
# data = "apple,banana,orange,grape"
# print(data.split(","))
# name = "Алексей"
# print(name.istitle())
# text = "Сегодня отличный день для прогулки"
# print(text.find("отличный"))
# numbers=int(input())
# print(round(math.sqrt(numbers),3))
# print(math.factorial(7))
# print(math.ceil(3.14159))
# print(math.floor(3.14159))
# print(math.radians(90))
# nums = 32
# print(math.log(nums,2))
# name = "Анна"
# age = 28
# print(f"{name} - {age} лет")

# a = 5
# b = 3
# print(f"{a} + {b} = {a+ b}")
# pi =3.1415926
# print(f"{pi:.2f}")

# try:
#     x = int(input("Введи число:"))
# except ValueError:
#     print("Это не число")
# try:
#     print("Открываем файл")
#     x = 1+1
# except ZeroDivisionError:
#     print("Ошибка деления")
# finally:
#     print("Закрываем файл")# выполняется всегда
# try:
#     x = int(input("Введи делитель:"))
#     result = 10 / x
# except ZeroDivisionError:
#     print("На ноль делить нельзя")
# except ValueError:
#     print("Введи число")

# def safe_divide(a,b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         return "Ошибка деление на 0"
#     except TypeError:
#         return "Ошибка неправильные типы данных"
#
# print(safe_divide(10,2))
# print(safe_divide(10,0))
# print(safe_divide(10,"a"))

# def save_divide(a, b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         return "деление на ноль запрещено"
#
# print(save_divide(10, 2))
# print(save_divide(5, 0))
# try:
#     numbers = int(input("Введи число:"))
#     print("Вы ввели число:", numbers)
# except ValueError:
#     print("Ошибка: введите число")
# try:
#     x = int(input("Число:"))
#     print("Работаем")
#     x = 1+1
# except ZeroDivisionError:
#     print("Ошибка деления")
# finally:
#     print("Завершаем работу")
# def check_age(age):
#    if age < 18:
#        raise ValueError ("Возраст должен быть больше 18")
#    else:
#        print("Доступ разрешен")
# check_age(25)
# try:
#     x = int(input("Введи число: "))
#     result = 100/x
#     print(result)
# except ValueError:
#     print("Вы ввели не число")
# except ZeroDivisionError:
#     print("На 0 делить нельзя")
# finally:
#     print("конец программы")

# def outer(x):
#     def inner(y):
#         return x + y
#     return inner
# f = outer(10)
# print(f(5)) #15
# print(f(20)) #30

# import math_utils
# print(math_utils.add(2,3))
# print(math_utils.multiply(4,5))

# open("my_file.txt", "x").close()
# with open("my_file.txt", "r") as f:
#     content = f.read()
#     print(content)
# with open("my_file.txt", "r") as f:
#     for line in f:
#         print(line)
import csv
import sys
from dis import code_info
# from itertools import count1
from operator import and_, index

# # запись
# with open("data.csv", "w", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerows(["имя", "возраст"])
#     writer.writerows(["Анна", 23])
#     writer.writerows(["Иван", 30])
#     #чтение
# with open("data.csv", "a", newline="") as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)

# with open("image.png", "rb") as f:
#     data = f.read()
# with open("image.png", "wb") as f:
#     f.write(data)

# inputs1 = str(input())
# inputs2 = str(input())
# if inputs1 == inputs2:
#     print("Пароль принят")
# else:
#     print("Пароль не принят")

# num = int(input())
# if num % 2 == 0:
#     print("Четное")
# else:
#     print("Нечетное")
# age = int(input("Enter your age: "))
# if age>=18:
#     print("доступ разрешен")
# else:
#     print("Доступ запрещен")

# numbers = int(input("Первое число:"))
# numbers2 = int(input("Второе число:"))
# if numbers <= numbers2:
#     print(numbers)
# else:
#     print(numbers2)

# numbers = int(input("Число: "))
# if numbers >= 0 and numbers < 17:
#     print("Принадлежит")
# else:
#     print("не принадлежит")


# numbers = int(input("Число: "))
# if numbers <= -3 or numbers >= 7:
#     print("Принадлежит")
# else:
#     print("Не принадлежит")

# num1 = int(input("A: "))
# num2 = int(input("B: "))
# num3 = int(input("C: "))
# if num1 + num2 > num3 and num1 + num3 > num2 and num2 + num3 > num1:
#     print("YES")
# else:
#     print("NO")
# year = int(input("Enter a year: "))
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print("YES")
# else:
#     print("NO")

# n = int(input())
# k = int(input())

# if n > k:
#     print("NO")
# elif n < k:
#     print("YES")
# else:
#     print("Dont know")
# a = int(input())
# b = int(input())
# c = int(input())
# nums = a + b + c - min(a, b, c) - max(a, b, c)
# print(nums)
# weigth = int(input())
# if weigth < 59:
#     print("Легкий вес")
# elif weigth < 64:
#     print("Первый полусредний вес")
# elif weigth < 69:
#     print("Полуследний вес")
# nums = int(input("Введите число 1: "))
# nums2 = int(input("Введите число 2: "))
# strings = (input("Введите строку : "))
#
# if strings == "+":
#     print(nums + nums2)
# elif strings == "-":
#     print(nums - nums2)
# elif strings == "*":
#     print(nums * nums2)
# elif  strings == "/":
#     if nums2 == 0:
#         print("На ноль делить нельзя!")
#     else:
#         print( nums /nums2)
# else:
#     print("Неверная операция")
# nums = float(input())
# if nums == 0:
#     print("Обратного числа не существует")
# else:
#     print(1/nums)
# tempF = float(input())
# print(5 / 9 * (tempF - 32))
# Считываем число с клавиатуры
# num = float(input())
#
# # Вычисляем дробную часть
# part = abs(num) - int(abs(num))
#
# # Выводим результат
# print(part)

# print("\"Python is a great language!\"" + "," + " said Fred. "+ "\"I don't ever remember having this much fun before.\"")

# name = (input())
# surname = (input())
# sim="!"
# str2 = "You have just delved into Python"
# print(f"Hello {name} {surname}{sim} {str2}")
# Hello Anthony Joshua! You have just delved into Python
# footboal = input()
# str = len(footboal)
# print(f"Футбольная команда {footboal} имеет длину {str} символов")
# a = (input())
# b = (input())
# c = (input())
# len1 = len(a)
# len2 = len(b)
# len3 = len(c)
# lenghts = sorted([len1, len2, len3])
# if lenghts[1] - lenghts[0] == lenghts[2] - lenghts[1]:
#     print("YES")
# else:
#     print("NO")
# world = input()
# if world == world.title():
#     print("YES")
# else:
#     print("NO")

# words = input()
# result = words.swapcase()
# print(result)
# words = input()
# result = words.lower()
# if "хорош" in result:
#     print("YES")
# else:
#     print("NO")
# words = input().split()
# print(len(words))
import re

# words = input()
# count = 0
# for i in range(10):
#     count+=words.count(str(i))
# print(count)
# words = input()
# for i in range(0, len(words), 2):
#     print(words[i])
# numbers = [1, 4, 7, 10, 13, 16, 19]
# numbers = list(map(int, input().split()))
# for number in numbers:
#     if number % 2 != 0:
#         print(number)

# words = input()
# for i in range(1, len(words) + 1):
#     print(words[-i])

# str1= input()
# str2= input()
# str3= input()
# nums = input()
# n = 0
# for num in nums:
#     n += int(num)
# print(n)

# numbers = [12.5, 3.1456, 1.34, 100]
# print(max(numbers))
# print(min(numbers))

# raibow = ['Red', 'Orange', 'Yellow', 'Green', 'Blue', 'Indigo', 'Violet']
#
# if raibow[3] == 'Green':
#     raibow[3] = 'Зеленый'
# if raibow[6] == 'Violet':
#     raibow[6] = 'Фиолетовый'
# print(raibow)

# n = int(input())
# lst = []
# for i in range(n):
#     lst.append(input())
# print(lst)

# nums = [5, 1, 2, 3, 4, 5]
# numb = []
# for i in range(nums):
#     numbers = int(input())
#     numb.append(numbers)
# print(numb)
# numbers = [1, 4, 7, 10, 13, 16, 19]
# fruits = ['яблоко', 'банан', 'вишня']
# count = 0
# for fruit in fruits:
#     count += 1
#     # print(fruit)
# print(count)
# for i, fruit in enumerate(fruits):
#     print(i,fruit)
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# sum = 0
# for num in nums:
#     sum += num
# print(sum)
# numbers = list(map(int, input().split()))
# for i in range(0, len(numbers), 2):
#     print(numbers[i])
# numbers = list(map(int, input().split()))
# count = 0
# sum = 0
# for number in numbers:
#     count += 1
#     sum += number
# print(sum / count)
# a = input()
# result = '\n'.join(c for c in a if not c.isdigit())
# print(result)
# a = input()
# b = input()
# count = 0
# for num in a:
#     if b in num:
#         count += 1
# print(count)

# a = input()
# total_sum = 0
#
# for char in a:
#     if char.lower() in "abi":  # учитываем и строчные, и заглавные
#         total_sum += 1
#
# print(total_sum)

# number = []
# for nums in range(1, 10):
#     if nums == 6:
#         break
#     print(nums)

# a = list(map(int, input().split()))
# b = list(map(int, input().split()))
# if sum(a) > sum(b):
#     print(1)
# else:
#     print(2)
# numbers = list(map(int, input().split()))
# index = 0
# while index < len(numbers):
#     if numbers[index] > 7:
#         print(numbers[index])
#     index += 1
# numbers = list(map(int, input().split()))
# index = 0
# while index < len(numbers):
#     # if numbers[index] % 2 == 0:
#     if numbers[index] % 2 != 0:
#         print(numbers[index])
#         break
#     index += 1

# numbers = list(map(int, input().split()))
# index = 0
# while index < len(numbers) and numbers[index] % 2 == 0:
#     print(numbers[index])
#     index += 1

# numbers = list(map(int, input().split()))
# index = 0
# while index < len(numbers):
#     if numbers[index] % 2 != 0:
#         print(numbers[index] * numbers[index])
#     index += 1
# num = 0
# while num < 5:
#     num += 1
#     if num == 2:
#         continue
#     print(num)

# for i in range(5):
#     print(i)
#
# films = input().split()
# num = 0
# while num < len(films) and films[num].isalpha():
#     print(films[num])
#     num += 1

# a = int(input())
# num = 1
# while num <= a:
#     if a % num == 0:
#         print(num)
#     num += 1
# a = int(input())
# b = int(input())
# day = 0
# current = a
# while current > b:
#     day += 1
#     current -= a * 0.1
# print(day)
# a = int(input())
# b = int(input())
# nums = b - a
# sum = 0
# while b > a:
#     nums += 1
#     sum += a
#     print(sum)
# a = int(input())
# b = int(input())
# sum = 0
# while a <= b:
#     sum += a
#     a += 1
# print(sum)
# for i in range(1,16):
#     if i == 13:
#         continue
#     print(i)
#
# my_set = {1,2,3,4,2,3}
# print(my_set)
# def add(a, b):
#     return a + b
# print(add(5, 7))

# arr = [[1,2,3]]*3
# print(arr)
# text = input()
# text1 = text.lower()
# while text == text1[::-1]:
#     print("Good")
#     break
# else:
#     print("Bad")
# n = int(input())
# count1 = 1
# while count1 <= n:
#     print(count1)
#     count1 += 1

# numbers = list(map(int, input().split()))
# ind = 0
# while ind < len(numbers) and numbers[ind] >7:
#     print(numbers[ind])
#     ind+=1
# numbers = list(map(int, input().split()))
# i = 0
# while i < len(numbers):
#     if numbers[i] < 0:
#         print(numbers[i])
#         break
#     i += 1

# numbers = list(map(int, input().split()))
# for i in numbers:
#     if i % 2 == 0:
#         continue
#     print(i)
# numbers = list(map(int, input().split()))
#
# positive_count = 0
# negative_count = 0
#
# i = 0
# while i < len(numbers):
#     if numbers[i] > 0:
#         positive_count += 1
#     elif numbers[i] < 0:
#         negative_count += 1
#     else:
#         continue
#     i += 1
#
# print(positive_count)
# print(negative_count)

numbers = list(map(int, input().split()))
for i in numbers:
    if i % 3 != 0 and i % 5 != 0:
        continue
    print(i)
