# Remove one key from a dictionary and print the updated dictionary.
student = {"name": "Amit", "marks": 45}
student["grade"] = "E"

print(student)

student.pop("grade")

print(student)