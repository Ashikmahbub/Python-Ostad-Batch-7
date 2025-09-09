class Car:
    def driver(self):
        return "New car released"
class Bike:
    def driver(self):
        return "New Bike Realeased"



class VehicleFactory:
    @staticmethod
    def publicdemand(type):
        if type == 'car':
            return Car()
        elif type == 'bike':
            return Bike()
        else:
            raise ValueError("Wrong Shop")




customer1=VehicleFactory.publicdemand('bike')
print(customer1.driver())