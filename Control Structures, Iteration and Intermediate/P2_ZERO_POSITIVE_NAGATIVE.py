# Method 1: Using nested if-else
val = float(input("Enter a value: "))

if val >= 0:
    # Nested if to separate zero from positive
    if val > 0:
        print(f"{val} is a Positive Number")
    else:
        print(f"{val} is Zero")
else:
    print(f"{val} is a Negative Number")

# Method 2: Using if-elif-else
print("\n--- Same check using if-elif-else ---")
if val > 0:
    print(f"{val} is a Positive Number")
elif val < 0:
    print(f"{val} is a Negative Number")
else:
    print(f"{val} is Zero")