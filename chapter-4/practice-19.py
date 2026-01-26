# Check if one set is a subset of another.
# Given a set, remove the smallest element using built-in functions.

A = {1, 2, 3}
B = {2, 3}

print(B.issubset(A))

A.remove(min(A))

print(A)
