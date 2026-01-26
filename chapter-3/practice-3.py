# Take a list of numbers as input and print the maximum and minimum value.

nums = list(map(int, input("Enter numbers: ").split()))

print("Minimum number: ", min(nums))
print("Maximum number: ", max(nums))