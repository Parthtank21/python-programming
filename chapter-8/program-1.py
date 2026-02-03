class Student:
    school_name = "Welcome School"

    def __init__(self, fullName: str, rollNo: int):
        self.name = fullName
        self.rollNo = rollNo
    
    def hello(self):
        print("Hello From", self.name)
    
    def get_rollno(self):
        return self.rollNo

s1 = Student("Parth Tank", 21)

print(s1.name)
print(s1.school_name)
s1.hello()
print(s1.get_rollno())
        