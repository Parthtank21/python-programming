# Take a list of numbers.
# Print True if the list is strictly increasing, else False.
# (Example: [1, 2, 3] → True, [1, 3, 2] → False)

nums = [1, 2, 3]

if(nums[0] < nums[1] and nums[1] < nums[2]):
    print("True")
else:
    print("False")