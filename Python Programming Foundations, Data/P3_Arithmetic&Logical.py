# Practical: Operators in Python

a = int(input("Enter first number (a) : "))
b = int(input("Enter second number (b): "))

# Arithmetic Operators
print("\n--- Arithmetic Operators ---")
print("Addition       :", a + b)
print("Subtraction    :", a - b)
print("Multiplication :", a * b)
print("Division       :", a / b)
print("Floor Division :", a // b)
print("Modulus        :", a % b)
print("Exponent       :", a ** b)

# Relational Operators
print("\n--- Relational Operators ---")
print("a > b  :", a > b)
print("a < b  :", a < b)
print("a == b :", a == b)
print("a != b :", a != b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)

# Logical Operators
print("\n--- Logical Operators ---")
print("AND :", a > 5 and b < 10)
print("OR  :", a > 20 or b < 10)
print("NOT :", not(a > b))

# Assignment Operators
print("\n--- Assignment Operators ---")
c = a
c += b
print("c += b :", c)
c -= b
print("c -= b :", c)
c *= b
print("c *= b :", c)
