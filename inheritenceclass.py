class Car:
    def __init__(self, make, brand):
        self.make = make
        self.brand = brand
    
    def running(self):
        self.accelerating = True
        return(self.accelerating)

class ElectricCar(Car):
    def __init__(self, make, brand, color):
        super().__init__(make, brand) #inheriting from super class (Car); __init__ attributes, brand and color
        self.color = color #new attribute for this inherited class

c1 = Car("corrola", "toyota")
c2 = ElectricCar("model S", "Tesla", "Black")

print(c2.color)
print(c2.make)
print(c2.running()) #inherits the functions defined as well