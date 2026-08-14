# создать декоратор который при каждом вызове функции выводит сообщение:
# Вызвана функция<имя функции>, а затем запускает саму функцию
def log_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Вызвана функция {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


@log_decorator
def logs():
    print(f"вызвана функция logs")
logs()
