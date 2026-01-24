marks = int(input("Enter marks (0-100): "))

if(marks >= 90):
    print("You got Grade A")
elif(marks >= 80 and marks < 90):
    print("You got Grade B")
elif(marks >= 70 and marks < 80):
    print("You got Grade C")
elif(marks >= 60 and marks < 70):
    print("You got Grade D")
else:
    print("You got grade E")
    
print("==========END==========")