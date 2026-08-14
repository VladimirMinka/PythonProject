class Car:
    wheels = 4  # атрибут класса

    def __init__(self, brand):
        self.brand = brand  # отрибут объекта
        # метод классса

    def drive(self):
        print(f"{self.brand} едет на {self.wheels} колесах")

        # метод класса
    @classmethod
    def change_wheels(cls, wheels):
        cls.wheels = wheels
        print(f"кол-во колес изменено на {cls.wheels}")
        #статический метод
    @staticmethod
    def info():
        print("Машина-транспортное средство")
        #Работаем с методами
car1 = Car("Supra")
car1.drive() # Supra едет на 4 колесах
Car.change_wheels(6)  # кол-во колес изменено на 6
car1.drive() #Supra едет на 6 колесах
Car.info()  #Машина-это транспортное средство
