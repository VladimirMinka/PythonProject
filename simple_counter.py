from contextlib import contextmanager
@contextmanager
def my_context():
    print("Начало блока")
    yield
    print("Конец блока")
with my_context():
    print("Работаем внутри")