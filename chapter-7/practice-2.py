with open("chapter-7/practice.txt", "r+") as f:
    data = f.read()

new_data = data.replace("Java", "Python")

with open("chapter-7/practice.txt", "w+") as f:
    f.write(new_data)

    
