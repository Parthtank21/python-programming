# Check if a given number exists in a set using conditionals.

nums = {1, 2, 3, 4, 5}
num_to_find = int(input("Enter number to find: "))

if(num_to_find in nums):
    print("EXISTS")
else:
    print("DOESN'T EXISTS")