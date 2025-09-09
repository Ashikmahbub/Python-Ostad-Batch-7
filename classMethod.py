class Employee:
    company_name = "Brikkhohaat"
    """docstring for ClassName."""
    def __init__(self,name,salary):
        self.name = name
        self._salary = salary
    
    def display_info(self,password):
        self.password = password
        if password == "admin":
            info = f"Eployee Name :{self.name} \n Salery : {self._salary}"
            print(info)
        

obj = Employee("Bogda",5000)
obj.display_info('admin')