percentage = float(input("Enter your percentage: "))

# Check for invalid input first
if percentage < 0 or percentage > 100:
    print("Invalid Input: percentage must be between 0 and 100")

else:
    # Grade calculation using if-elif-else
    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    elif percentage >= 50:
        grade = "E"
    else:
        grade = "F"

    print("Percentage:", percentage)
    print("Grade     :", grade)

    # Nested if for result
    if grade == "F":
        print("Result    : Fail")
    else:
        print("Result    : Pass")