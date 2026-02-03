class User:
    name = "username"

    def __init__(self, name):
        # User.name = name
        # self.__class__.name = name
        self.name = name

    @classmethod
    def change_name(cls, name):
        cls.name = name 

u1 = User("Parth")

print(u1.name)
print(User.name)

u1.change_name("Parth")

print(User.name)

