# 1. List Comprehension
print("--- List Comprehension ---")
square = [i ** 2 for i in range(1, 11)]
print("Squares           :", square)

even_square = [i ** 2 for i in range(1, 11) if i % 2 == 0]
print("Squares of even   :", even_square)

names = ["HJ", "PG", "PM", "HR", "VJ"]
lower_names = [n.lower() for n in names]
print("Lowercase names   :", lower_names)

# 2. Dictionary Comprehension
print("\n--- Dictionary Comprehension ---")
square_dict = {i: i ** 2 for i in range(1, 6)}
print("Number : Square   :", square_dict)

even_dict = {i: i ** 2 for i in range(1, 11) if i % 2 == 0}
print("Even number : Square:", even_dict)

name_dict = {n: len(n) for n in names}
print("Name : Length     :", name_dict)

# 3. Set Comprehension
print("\n--- Set Comprehension ---")
square_set = {i ** 2 for i in range(1, 6)}
print("Squares           :", square_set)

remainder_set = {i % 3 for i in range(1, 11)}
print("Unique remainders :", remainder_set)

first_letters = {n[0] for n in names}
print("Unique first letters:", first_letters)