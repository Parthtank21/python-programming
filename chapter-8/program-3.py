class Car:
    wheels = 4

    @staticmethod
    def start():
        print("Car started...")

    @staticmethod
    def stop():
        print("Car stopped...")

class Toyota(Car):
    def __init__(self, name):
        self.name = name

class Lexus(Toyota):
    def __init__(self, name, model):
        super().__init__(name)
        self.model = model

c1 = Toyota("Fortuner")
c2 = Toyota("Innova")

l1 = Lexus("L Series", "L10")

# print(c1.name)
# print(c1.wheels)
# c1.start()

l1.start()
print(l1.name)
print(l1.model)