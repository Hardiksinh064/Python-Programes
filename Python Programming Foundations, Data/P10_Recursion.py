
# Recursive function for factorial
def factorial(n):
    # Base case: stops the recursion
    if n == 0 or n == 1:
        return 1
    # Recursive case: function calls itself with a smaller value
    else:
        return n * factorial(n - 1)


# Recursive function for Fibonacci
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

num = int(input("Enter a number: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("\n--- Factorial using Recursion ---")
    print("Factorial of", num, ":", factorial(num))

    print("\n--- Fibonacci Series using Recursion ---")
    print("First", num, "terms:", end=" ")
    for i in range(num):
        print(fibonacci(i), end=" ")
    print()