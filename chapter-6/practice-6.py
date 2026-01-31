fruits = ["Apple", "Mango", "Banana", "Watermelon", "Muskmelon"]

def print_items(list, n):
    if(n == 0):
        return
    print(list[n - 1])
    print_items(list, n - 1)

print_items(fruits, len(fruits))
    