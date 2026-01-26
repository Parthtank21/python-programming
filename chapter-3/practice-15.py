# Take a list of numbers.
# If the list length is odd, print the middle element.
# If even, print the sum of two middle elements.

nums = [10, 20, 30, 40, 50, 60, 70, 80]

if(len(nums) % 2 == 1):
    print(nums[len(nums) // 2])
else:
    idx = len(nums) // 2
    print(nums[idx] + nums[idx - 1])