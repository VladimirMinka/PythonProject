class Vehicle():
    def __init__(self, brand):
        self.brand = brand

    def drive(self):
        print(f"Машина {self.brand} едет")


class Car(Vehicle):
        def open_truck(self):
            print("Багажник открыт")


car = Car("Toyota")
car.drive()
car.open_truck()
