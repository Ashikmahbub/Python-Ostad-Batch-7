class Laptop:
    """docstring for ClassName."""
    def __init__(self,brand):
        self.brand = brand
        
        
class Student:
    """docstring for ClassName."""
    def __init__(self,name,laptop):
        self.name = name
        self.laptop = laptop
        
    
    def display_student_info(self):
        info = f"{self.name} has a {self.laptop.brand} laptop"
        print(info)

    
laptop =Laptop("Lenovo")
student =Student("Ashraf",laptop)
student.display_student_info()