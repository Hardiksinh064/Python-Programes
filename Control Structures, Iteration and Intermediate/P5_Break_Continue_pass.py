# 1. break statement: stops the loop completely
print("--- break statement ---")
for i in range(1, 11):
    if i == 5:
        print("\nLoop stopped at", i)
        break
    print(i, end=" ")

# 2. continue statement: skips the current iteration only
print("\n\n--- continue statement ---")
for i in range(1, 11):
    if i == 5:
        continue        # skips 5
    print(i, end=" ")

# 3. pass statement: does nothing, acts as a placeholder
print("\n\n--- pass statement ---")
for i in range(1, 11):
    if i == 5:
        pass            # nothing happens here, loop goes on normally
    print(i, end=" ")

# 4. pass as a placeholder in an empty function
def future_function():
    pass                # function body will be written later

future_function()

# 5. break in a while loop (search example)
print("\n\n--- break in while loop ---")
numbers = [4, 8, 15, 16, 23, 42]
target = int(input("Enter a number to search: "))
i = 0
while i < len(numbers):
    if numbers[i] == target:
        print(target, "found at index", i)
        break
    i += 1
else:
    print(target, "not found in the list")