# ---------- Mutable Object: List ----------
print("--- Mutable Object: List ---")
list1 = [10, 20, 30]
print("Before        :", list1)
print("ID before     :", id(list1))

list1[0] = 100
list1.append(40)

print("After         :", list1)
print("ID after      :", id(list1))
print("Same object?  :", "Yes, list was changed in place")

# ---------- Mutable Object: Dictionary ----------
print("\n--- Mutable Object: Dictionary ---")
d = {"name": "Hardik", "age": 20}
print("Before        :", d)
d["age"] = 21
print("After         :", d)

# ---------- Immutable Object: Tuple ----------
print("\n--- Immutable Object: Tuple ---")
tuple1 = (10, 20, 30)
print("Tuple         :", tuple1)

try:
    tuple1[0] = 100
except TypeError as e:
    print("Error         :", e)

# ---------- Immutable Object: String ----------
print("\n--- Immutable Object: String ---")
s = "Python"
print("String        :", s)
print("ID before     :", id(s))

try:
    s[0] = "J"
except TypeError as e:
    print("Error         :", e)

s = s + " Programming"   # creates a new object
print("New string    :", s)
print("ID after      :", id(s), "(different, new object created)")

# ---------- Immutable Object: Integer ----------
print("\n--- Immutable Object: Integer ---")
x = 10
print("x =", x, "ID:", id(x))
x = x + 1
print("x =", x, "ID:", id(x), "(different, new object created)")