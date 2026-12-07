student = {"name": "Santosh", "age": 21, "course": "Python"}

print("Dictionary:", student)
print("Name:", student["name"])

student["city"] = "Pune"
print("After adding city:", student)

del student["age"]
print("After deleting age:", student)

sorted_student = dict(sorted(student.items()))
print("Sorted dictionary:", sorted_student)

extra = {"roll_no": 101, "year": "Second"}
merged = student | extra
print("Merged dictionary:", merged)
