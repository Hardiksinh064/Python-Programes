# Create Dictionary
student = {
    "name": "Hardik",
    "age": 20,
    "course": "Python"
}

print("--- Create and Access ---")
print("Dictionary   :", student)
print("Length       :", len(student))
print("Name         :", student["name"])
print("Using get()  :", student.get("age"))
print("Missing key  :", student.get("marks", "Not found"))
print("'course' in dictionary:", "course" in student)

# Dictionary Methods
print("\n--- Dictionary Methods ---")
print("Keys   :", student.keys())
print("Values :", student.values())
print("Items  :", student.items())

# Add, Update, Remove
print("\n--- Add, Update and Remove ---")
student["city"] = "Gujarat"
print("After add     :", student)

student["age"] = 21
print("After update  :", student)

student.update({"age": 22, "grade": "A"})
print("After update():", student)

removed = student.pop("grade")
print("After pop     :", student, "(removed:", removed, ")")

del student["city"]
print("After del     :", student)

# Iteration
print("\n--- Iteration ---")
print("Keys:")
for key in student:
    print(key)

print("Values:")
for value in student.values():
    print(value)

print("Key-Value pairs:")
for key, value in student.items():
    print(key, ":", value)

# Clear
student.clear()
print("\nAfter clear():", student)