# Импорт только определённых имён
from mymath import add, multiply

# Теперь функции доступны напрямую, без префикса mymath.
print(f"5 + 3 = {add(5, 3)}")       # 5 + 3 = 8
print(f"5 * 3 = {multiply(5, 3)}")  # 5 * 3 = 15

# Остальные имена (subtract, divide, PI) здесь недоступны.
# print(subtract(5, 3))  # NameError
