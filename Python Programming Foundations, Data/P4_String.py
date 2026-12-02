s = input("Enter a string: ")

# Basic Operations
print("\n--- Basic Operations ---")
print("String          :", s)
print("Length          :", len(s))
print("First character :", s[0])
print("Last character  :", s[-1])

# Slicing
print("\n--- Slicing ---")
print("First 6 characters :", s[0:6])
print("Last 3 characters  :", s[-3:])
print("Every 2nd character:", s[::2])
print("Reverse            :", s[::-1])

# Formatting
print("\n--- Formatting ---")
name = "Hardik"
age = 20

print("Using % operator :", "My name is %s and my age is %d" % (name, age))
print("Using format()   :", "My name is {} and my age is {}".format(name, age))
print("Using f-string   :", f"My name is {name} and my age is {age}")

# Built-in String Functions
print("\n--- Built-in String Functions ---")
print("upper()      :", s.upper())
print("lower()      :", s.lower())
print("title()      :", s.title())
print("replace()    :", s.replace("Python", "Java"))
print("count('m')   :", s.count("m"))
print("find()       :", s.find("Programming"))
print("split()      :", s.split())
print("join()       :", "-".join(s.split()))
print("strip()      :", s.strip())
print("startswith() :", s.startswith("Python"))
print("endswith()   :", s.endswith("ing"))
print("isalpha()    :", s.isalpha())