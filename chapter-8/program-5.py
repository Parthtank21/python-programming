class User:
    def __init__(self, name, age):
        self.name = name
        self.__age = age # Private

    def get_age(self):
        return self.__age

u1 = User("Parth", 24)
u2 = User("Om", 23)

print(u1.name)
print(u1.__age)
print(u1.get_age())