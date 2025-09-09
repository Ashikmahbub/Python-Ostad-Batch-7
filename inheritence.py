class GrandFather:
    def __init__(self,color,first_name,):
        self.color = color
        self.first_name = first_name
        self.__jomirkagoj = "40decimallands" #private
class Father(GrandFather):

    def __init__(self,hobby,color,first_name):
        super().__init__(color,first_name)
        self.hobby = hobby
class Children(Father,GrandFather):
    def __init__(self,fashion,hobby,color,first_name):
        Father.__init__(self,hobby,color,first_name)
        GrandFather.__init__(self,color,first_name)
        self.fashion = fashion
    def display_info(self):
        info = f"My name is {self.first_name}\nI am {self.fashion}\nMy favorite color is {self.color} lands {self._GrandFather__jomirkagoj}\n"
        return info



gf1 = GrandFather("Red","Abdul")
f1 = Father('Football',"Black","Akram")

child = Children("Modern Boy","Badminton","Red","Ashik")
print(child.display_info())

