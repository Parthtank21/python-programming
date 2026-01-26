physics_marks = int(input("Enter physics marks: "))
chemistry_marks = int(input("Enter chemistry marks: "))
maths_marks = int(input("Enter maths marks: "))

marks = {}
marks.update({
    "physics": physics_marks,
    "chemistry": chemistry_marks,
    "maths": maths_marks
})

print(marks)