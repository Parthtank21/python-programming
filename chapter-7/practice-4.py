with open("chapter-7/nums.txt", "r") as f:
    data = f.read()
    nums = data.split(",")
    count = 0

    for item in nums:
        if(int(item) % 2 == 0):
            count += 1

    print(count)