class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property
    def percentage(self):
        return str(round(((self.phy + self.chem + self.math) / 3), 2)) + "%"


s = Student(89, 90, 88)
print(s.percentage)
s.math = 98
print(s.percentage)

print(type(s))