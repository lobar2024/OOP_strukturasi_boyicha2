class Transport:
    def __init__(self, nomi, price):
        self.nomi = nomi
        self.__price = price   

    def get_price(self):
        return self.__price

    def move(self):
        return "Transport harakatlanmoqda"

class Car(Transport):
    def __init__(self, nomi, price, speed):
        super().__init__(nomi, price)   
        self.speed = speed


    def move(self):
        return f"{self.nomi} mashina {self.speed} km/h tezlikda yurmoqda"


class Bicycle(Transport):
    def __init__(self, nomi, price, type_bike):
        super().__init__(nomi, price)
        self.type_bike = type_bike


    def move(self):
        return f"{self.nomi} velosiped pedal bilan yurmoqda"



c = Car("BMW", 50000, 250)
b = Bicycle("BMX", 500, "sport")

print(c.move())
print(b.move())

print(c.get_price()) 
