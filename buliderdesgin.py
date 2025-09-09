class Computer:

    def __init__(self,cpu,ram,storage):
        self.cpu = cpu
        self.ram = ram
        self.storage = storage
    def __str__(self):
        return f"Computer Features:\n CPU: {self.cpu}\n RAM:{self.ram}\n STORAGE:{self.storage}"
class ComputerBuilder:
    def __init__(self):
        self.storage = None
        self.ram = None
        self.cpu = None
    def set_cpu(self,cpu):
        self.cpu = cpu
        return self

    def set_ram(self,ram):
        self.ram = ram
        return self
    def set_storage(self,storage):
        self.storage = storage
        return self

    def build(self):
        return Computer(self.cpu,self.ram,self.storage)


pc= ComputerBuilder()
pc.set_cpu("Ryzen 5")
pc.set_ram("16 GB")
pc.set_storage("256 GB Storage")
print(pc.build())