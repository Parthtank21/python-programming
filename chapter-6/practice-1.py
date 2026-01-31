def print_len(ls: list):
    if(type(ls) != list):
        print("Please pass list")
        return False

    list_length = len(ls)
    print("List length is", list_length)
    return list_length

print_len([1, 2, 3, 4, 5])
print_len([1, 2, 3])
print_len(1)