class Department:
    def __init__(self,name):
        self.name = name
        
class University:

    def __init__(self,name):
        self.name = name
        self.departments = []
    def add_department(self,department):

        self.departments.append(department)
    def show_department(self):

        return [department.name for department in self.departments]


dp1 = Department("Math")
dp2 = Department("Physics")
dp3 = Department("Chemistry")

uni1 = University("Ahsanullah University")
uni1.add_department(dp1)
uni1.add_department(dp2)
uni1.add_department(dp3)
print(uni1.show_department())
