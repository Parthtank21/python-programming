class A:
    varA = "Hello From Class A"
    def __init__(self, nameA):
        self.nameA = nameA

class B:
    varB = "Hello From Class B"
    def __init__(self, nameB):
        self.nameB = nameB

class C(A, B):
    varC = "Hello From Class C"

    def __init__(self, nameA):
        super().__init__(nameA)
    
c1 = C("C to A")
print(c1.varA)
print(c1.varB)
print(c1.varC)
print(c1.nameA)