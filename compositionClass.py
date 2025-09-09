class Engine:
    def __init__(self,power):
        self.power = power



class Car:
    def __init__(self,brand ,power):
        self.brand = brand
        self.engine = Engine(power)

    def showdetails(self):
        info = f"{self.brand} has a engine {self.engine.power} HP"

        print(info)


mycar = Car("Aston Martin",100)
mycar.showdetails()