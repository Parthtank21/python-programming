# WAP to find the greatest of 3 numbers entered by the user
num1, num2, num3 = map(int, input("Enter 3 numbers: ").split())

if(num1 >= num2 and num1 >= num3):
    greatest = num1
if(num2 >= num1 and num2 >= num3):
    greatest = num2
if(num3 >= num1 and num3 >= num2):
    greatest = num3
print("Greatest number is ", greatest)

# Alternative Approch
if(num1 >= num2 and num1 >= num3):
    print("GREATEST: ", num1)
elif(num2 >= num3):
    print("GREATEST: ", num2)
else:
    print("GREATEST: ", num3)

