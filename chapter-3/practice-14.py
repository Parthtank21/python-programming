# Swap the first and last elements 

nums = [10, 20, 30, 40, 50]

temp = nums[0]
nums[0] = nums[-1]
nums[-1] = temp

print(nums)