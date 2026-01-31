nums = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
x = int(input("Enter number: "))

for index, item in enumerate(nums, start=0):
    if(item == x):
        print("Item found at index", index)
        break
else:
    print("Item not found")

