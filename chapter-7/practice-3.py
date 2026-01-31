def check_for_word(filepath: str, word: str):
    with open(filepath) as f:
        data = f.read()

        if(data.find(word) != -1):
            print("Found")
        else:
            print("Not Found")

# check_for_word("chapter-7/practice.txt", "learning")

def check_for_word_by_line(filepath: str, word: str):
    with open(filepath, "r") as f:
        data = f.readlines()
        index = 1

        for lines in data:
            if(lines.find(word) != -1):
                print(index)
                break
            index += 1
        else:
            print("Not Found")

# check_for_word_by_line("chapter-7/practice.txt", "learning")

def check_for_line(filepath: str, word: str):
    data = True
    line = 1

    with open(filepath, 'r') as f:
        while data:
            data = f.readline()

            if(word in data):
                print(line)
                return
            line += 1

    return -1

check_for_line("chapter-7/practice.txt", "likea")