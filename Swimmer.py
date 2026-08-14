class Swimmer:
    def swim(self):
        print("Swimm")


class Walker:
    def walk(self):
        print("Walker")


class Duck(Swimmer, Walker):
    pass


duck = Duck()
duck.swim()
duck.walk()
