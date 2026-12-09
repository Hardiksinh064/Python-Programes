
num = int(input("Enter a number: "))
limit = int(input("Enter the limit (up to which number): "))

# Method 1: Using for loop
print(f"\n--- Multiplication Table of {num} (for loop) ---")
for i in range(1, limit + 1):
    print(f"{num} x {i} = {num * i}")

# Method 2: Using while loop (for comparison)
print(f"\n--- Multiplication Table of {num} (while loop) ---")
i = 1
while i <= limit:
    print(f"{num} x {i} = {num * i}")
    i += 1