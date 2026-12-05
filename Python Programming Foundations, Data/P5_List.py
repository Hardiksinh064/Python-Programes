# Create a list
numbers = [10, 20, 30, 40, 50]
print("List:", numbers)
print("Length:", len(numbers))

# Indexing
print("\n--- Indexing ---")
print("First element :", numbers[0])
print("Last element  :", numbers[-1])

# Slicing
print("\n--- Slicing ---")
print("First 3 elements :", numbers[0:3])
print("Last 2 elements  :", numbers[-2:])
print("Every 2nd element:", numbers[::2])
print("Reverse          :", numbers[::-1])

# List Operations
print("\n--- List Operations ---")
numbers.append(60)
print("After append :", numbers)

numbers.insert(1, 15)
print("After insert :", numbers)

numbers.remove(20)
print("After remove :", numbers)

popped = numbers.pop()
print("After pop    :", numbers, "(removed:", popped, ")")

numbers.extend([70, 80])
print("After extend :", numbers)

numbers.sort(reverse=True)
print("After sort   :", numbers)

numbers.reverse()
print("After reverse:", numbers)

# List Comprehension
print("\n--- List Comprehension ---")
square = [x * x for x in numbers]
print("Squares      :", square)

even = [x for x in numbers if x % 20 == 0]
print("Divisible by 20:", even)