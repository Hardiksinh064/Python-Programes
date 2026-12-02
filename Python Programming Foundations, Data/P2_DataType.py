# Practical: Different Data Types and Type Casting in Python

# Different Data Types
a = 10
b = 10.5
c = "Python"
d = True

print("Integer  :", a, type(a))
print("Float    :", b, type(b))
print("String   :", c, type(c))
print("Boolean  :", d, type(d))

# Type Casting
x = "100"
y = int(x)

print("\nBefore casting:", x, type(x))
print("After casting :", y, type(y))

# Extra casting examples
print("\nint to float :", float(a))
print("float to int :", int(b))
print("int to string:", str(a))