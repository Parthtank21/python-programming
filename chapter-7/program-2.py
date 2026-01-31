with open("chapter-7/test.txt") as f:
    data = f.read()
    print(data)

with open("chapter-7/sample.txt", "w") as f:
    f.write("Hello")