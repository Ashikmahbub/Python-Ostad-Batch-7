class Singleton:
    __instance = None       #class variable
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(Singleton,cls).__new__(cls)
        return cls.__instance

ob1 = Singleton()
ob2 = Singleton()
print(ob1 is ob2)