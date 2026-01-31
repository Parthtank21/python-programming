nums = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

i = 0

while i < len(nums):
    if(nums[i] == 12):
        print("Number Found At Index", i)
        break
    else:
        print("Finding...")
    i += 1

print("END OF LOOP")
