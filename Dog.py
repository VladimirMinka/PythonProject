class Dog:
    species = "Собака"

    def __init__(self, name, age):
        self.name = name
        self.age = age

        def bark(self):
            print(f"{self.name} лает")


dog1 = Dog("Клод", 3)
dog2 = Dog("Тайга", 2)
print(f"{dog1.name},  возраст {dog1.age}, вид {dog1.species}")
print(f"{dog2.name},  возраст {dog2.age}, вид {dog2.species}")
