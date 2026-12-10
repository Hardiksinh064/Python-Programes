# 1. List
numbers = [10, 20, 30, 40, 50]

print("--- Iterating over a List ---")
for num in numbers:
    print(num, end=" ")

print("\n\nUsing enumerate():")
for index, num in enumerate(numbers):
    print("Index", index, ":", num)

print("\nUsing range(len()):")
for i in range(len(numbers)):
    print("numbers[", i, "] =", numbers[i])

total = 0
for num in numbers:
    total += num
print("\nSum of list elements:", total)

# 2. String
name = "Python Programming"

print("\n--- Iterating over a String ---")
for ch in name:
    print(ch, end=" ")

vowels = 0
for ch in name.lower():
    if ch in "aeiou":
        vowels += 1
print("\n\nNumber of vowels:", vowels)

# 3. Tuple
colors = ("red", "green", "blue")

print("\n--- Iterating over a Tuple ---")
for color in colors:
    print(color)

# 4. Set
unique = {1, 2, 3}

print("\n--- Iterating over a Set ---")
for item in unique:
    print(item)

# 5. Dictionary
student = {
    "name": "Hardik",
    "age": 20,
    "course": "Python"
}

print("\n--- Iterating over a Dictionary ---")
print("Keys:")
for key in student.keys():
    print(key)

print("\nValues:")
for value in student.values():
    print(value)

print("\nKey-Value pairs:")
for key, value in student.items():
    print(key, ":", value)