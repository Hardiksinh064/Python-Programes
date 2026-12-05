# 1. Function without argument
print("--- Function without argument ---")
def hello():
    print("Hello Python")

hello()

# 2. Function with argument (required argument)
print("\n--- Function with argument ---")
def greet(name):
    print("Hello", name)

greet("Hardiksinh")

# 3. Function with multiple arguments and return value
print("\n--- Function with return value ---")
def add(a, b):
    return a + b

result = add(10, 20)
print("Addition:", result)

# 4. Function with default argument
print("\n--- Default argument ---")
def student(name, age=18):
    print("Name:", name)
    print("Age :", age)

student("Hardik")
student("Rahul", 20)

# 5. Keyword arguments
print("\n--- Keyword arguments ---")
student(age=22, name="Amit")

# 6. Variable-length arguments
print("\n--- Variable-length arguments ---")
def total(*numbers):
    return sum(numbers)

print("Sum of 1, 2, 3     :", total(1, 2, 3))
print("Sum of 10, 20, 30, 40:", total(10, 20, 30, 40))

def display(**details):
    for key, value in details.items():
        print(key, ":", value)

display(name="Hardik", city="Rajkot", course="Python")

# 7. Function returning multiple values
print("\n--- Multiple return values ---")
def calculate(a, b):
    return a + b, a - b, a * b

s, d, m = calculate(10, 5)
print("Sum:", s, "Difference:", d, "Product:", m)

# 8. Lambda function
print("\n--- Lambda function ---")
square = lambda x: x * x
print("Square of 5:", square(5))

# 9. Function with user input
print("\n--- Function with user input ---")
def even_odd(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"

num = int(input("Enter a number: "))
print(num, "is", even_odd(num))