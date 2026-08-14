class Car2:
    model = ""
    year = 0
    capacity = 0
    price = 0
    mileage = 0
    wheels = 4

    def __init__(self, model, year, capacity, price, mileage, wheels):
        self.model = model
        self.year = year
        self.capacity = capacity
        self.price = price
        self.mileage = mileage
        self.wheels = wheels


class Truck(Car2):
    wheels = 8

    def __init__(self, model, year, capacity, price, mileage, wheels=8):
        super().__init__(model, year, capacity, price, mileage, wheels)

    def description(self):
        return (f"{self.model} - модель {self.year} - год выпуска {self.capacity} - мощность двигателя"
                f" {self.price} - цена {self.mileage} - пробег {self.wheels} - кол-во шин")


kamaz = Truck("Kamaz", 2000, 3400, 100000, 100, 8)
print(kamaz.description())
