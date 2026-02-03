class Student:
    def __init__(self, name):
        self.name = name


s1 = Student("Parth")
s1.__init__("Om")
print(s1.name)
del s1

print(s1)