class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_average(self):
        print(sum(self.marks) / len(self.marks))


s1 = Student("Parth", [10, 20, 30])
s1.get_average()
        