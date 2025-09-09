class Employee:
    company_name = "Brikkhohaat"
    """docstring for ClassName."""
    def __init__(self,name,salary):
        self.name = name
        self._salary = salary
    @property 
    def get_salery(self):
        return self._salary
emp1 = Employee('Zobbar',60000)

print(emp1.get_salery)