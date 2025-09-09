class Car:
    """docstring for ClassName."""
    
  
    # def __init__(self):
    #     self.brand = ""
    #     self.name = ""
    
    # def __init__(self,brand,model):
    #     self.brand = brand
    #     self.model = model
        
    def __init__(self,brand="Honda",model = "Aston Martin"):
        self.brand = brand
        self.model = model
        
        
    def display_info(self):
        info = f" Car Brand :{self.brand} Car Model: {self.model} Released in 2000"
        print(info)
car = Car()

car.display_info()         
    