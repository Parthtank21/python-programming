# Print multiplication table of a number n

n = int(input("Enter number: "))
m = 1

while m <= 10:
    print(n, "*", m, "=", n * m) 
    m += 1