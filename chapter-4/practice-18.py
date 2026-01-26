# Take two sets and check if they are disjoint.

A = {1, 2, 3}
B = {4, 5, 6}

if(len(A.intersection(B)) == 0):
    print("BOTH SETS ARE DISJOINT")
else:
    print("BOTH SETS ARE NOT DISJOINT")
