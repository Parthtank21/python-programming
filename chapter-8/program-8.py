class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img
    
    def __add__(self, obj):
        newReal = self.real + obj.real
        newImg = self.img + obj.img
        return Complex(newReal, newImg)

    def __sub__(self, obj):
        newReal = self.real - obj.real
        newImg = self.img - obj.img
        return Complex(newReal, newImg)

    def show_number(self):
        print(self.real, "i +", self.img, "j")

num1 = Complex(5, 8)
num1.show_number()
num2 = Complex(3, 9)
num2.show_number()

num3 = num1 - num2
num3.show_number() 