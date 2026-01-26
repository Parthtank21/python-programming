# Take a tuple of numbers and check if a number exists in the tuple.

t = tuple(map(int, input("Enter numbers: ").split()))
num = int(input("Enter number to find: "))

if(num in t):
    print("Number exists")
else:
    print("Number doesn't exists")