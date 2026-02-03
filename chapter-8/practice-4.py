class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def show_details(self):
        print("Role ->", self.role)
        print("Department ->", self.department)
        print("Salary ->", self.salary)

class Engineer(Employee):
    def __init__(self, name, age, salary):
        super().__init__("Engineer", "IT", salary)
        self.name = name
        self.age = age
    
    def show_details(self):
        print("Name ->", self.name)
        print("Age ->", self.age)
        super().show_details()

e1 = Employee("Accountant", "Finance", 50000)

e2 = Engineer("Parth", 25, 850000)

e2.show_details()