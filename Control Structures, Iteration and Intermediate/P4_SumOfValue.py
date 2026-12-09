number = int(input("Enter a number: "))

# Method 1: Using % and // operators
n = abs(number)      # abs() handles negative numbers
total = 0

print("\n--- Method 1: Using % and // ---")
while n > 0:
    digit = n % 10          # get the last digit
    total = total + digit   # add it to the sum
    print("Digit:", digit, "| Sum so far:", total)
    n = n // 10             # remove the last digit

print("Sum of digits:", total)

# Method 2: Using string indexing
print("\n--- Method 2: Using string ---")
num_str = str(abs(number))
total2 = 0
i = 0
while i < len(num_str):
    total2 = total2 + int(num_str[i])
    i = i + 1

print("Sum of digits:", total2)