# def say(dog, cat):
#         print(f"собака {dog} гавкает, а кошка {cat} мяукает")
# say("Полкан", "Барсик")
# Чтение входных данных
# fruit = ["apple", "banana", "cherry"]
# for fruits in fruit:
#     print(f"фрукты {fruits}")
# N = int(input())

# Ваш код здесь
# total = 0
# for i in range(1, N+1):
#     if i % 2 == 0:
#         total += i
# print(total)

# n = int(input())
#
# # Ваш код здесь
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(f"*", end="")
#     print()
# fruits = ["яблоко", "банан"]


# print(fruits[::2])
#
# numbers = list(map(int, input().split()))

# # Выведите первый элемент списка
# print(f"Первый элемент - {fruits[0]}")
# print(f"последний элемент - {fruits[-1]}")
# if len(fruits) >= 3:
#     print(f"Третий элемент - {fruits[2]}")
# else:
#     print("No third element")
#
# numbers = list(map(int, input().split()))
#
# # Добавьте число 100 в конец списка
# numbers.append(100)
#
# # Удалите первый элемент из списка
# del numbers[0]
#
# # Выведите измененный список в одну строку, с элементами, разделенными пробелами
# print(*numbers)
#
#
# def calculate_stats(a, b):
#     return a + b, a * b, (a + b) / 2
# # Считываем ввод
# a, b = map(int, input().split())
#
# results = calculate_stats(a, b)
#
# print(results[0])
# print(results[1])
# print(results[2])

#
# def find_common_elements(list1, list2):
#     # Ваш код здесь
#     return sorted(list(set(list1) & set(list2)))
#
# # Считываем два списка
# list1 = input().split()
# list2 = input().split()
#
# # Находим и выводим общие элементы в алфавитном порядке
# result = find_common_elements(list1, list2)
# print(result)
# numbers = [3, 1, 4, 1, 5, 9, 2, 6]
# numbers.sort()
# print(numbers)
# grades = {"Мария": 5, "Илья": 5, "Сергей": 4, "Ольга": 3}
# print(grades["Илья"])

# names = input().split()
# grades = list(map(int, input().split()))
# # Создайте словарь, где ключи - имена студентов, а значения - их оценки
# students = dict(zip(names, grades))
#
# # Выведите полученный словарь
# print(students)


# # Создайте функцию для подсчета частоты слов в тексте
# def count_frequency(text):
#     counts = {}
#     for word in text:
#         counts[word] = counts.get(word, 0) + 1
#     return counts
#
# # Считываем текст
# text = input().split(' ')
# counts = count_frequency(text)
# # Вызываем функцию для получения словаря частот
# word_counts = count_frequency(text)
# # Выводим словарь частот
# print(word_counts)
# from math import sqrt
#
# # Чтение координат точек
# x1, y1 = map(float, input().split())
# x2, y2 = map(float, input().split())
#
# # Ваш код здесь
# distance = sqrt((x1 - x2)**2 + (y1 - y2)**2)
# # Вывод результата с точностью до 2 знаков после запятой
# print(f"{distance:.2f}")
# from datetime import datetime, timedelta

# Чтение входных данных: дата и количество дней
# date_str = input()  # Формат даты: DD.MM.YYYY
# days = int(input())
# result = input()
# # Ваш код здесь
# # 1. Преобразуйте строку даты в объект datetime
# # 2. Добавьте или вычтите указанное количество дней
# # 3. Отформатируйте результат в формате DD.MM.YYYY
# data_obj = datetime.strptime(date_str, '%d.%m.%Y')
# if result == "-":
#     result_date = data_obj - timedelta(days=days)
# else:
#     result_date = data_obj + timedelta(days=days)
# # Вывод результата
# print(result_date.strftime('%d.%m.%Y'))
# Чтение входных данных: дата и количество дней
# date_str = input()  # Формат даты: DD.MM.YYYY
# days = int(input())

# Ваш код здесь
# 1. Преобразуйте строку даты в объект datetime
# 2. Добавьте или вычтите указанное количество дней
# 3. Отформатируйте результат в формате DD.MM.YYYY
# data_obj = datetime.strptime(date_str, '%d.%m.%Y')
# result_date = data_obj + timedelta(days=days)
# # Вывод результата
# print(result_date.strftime('%d.%m.%Y'))
class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        return f"{self.name} издаёт звук."


class Dog(Animal):
    def sound(self):
        return "{self.name} лает:Гав!"
        # Верните строку вида: "{имя} лает: Гав!"
        pass


name = input()

animal = Animal(name)
dog = Dog(name)

print(animal.sound())
print(dog.sound())
