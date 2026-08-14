class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        # Ваш код тут.
        # Установите self._age, только если value
        # это число от 0 до 120 включительно.
        # Иначе ничего не меняйте.
        if value >= 0 and value <= 120:
            self._age = value


name = input()
initial_age = int(input())
new_age = int(input())

p = Person(name, initial_age)
p.age = new_age

print(p.name)
print(p.age)
