# Convert a tuple into a list, modify one element, and convert it back into a tuple.

t = (1, 2, 3, 4, 5)
l = list(t)
l[1] = 6
t = tuple(l)

print(t)