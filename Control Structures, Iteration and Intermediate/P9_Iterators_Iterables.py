# 1. Iterable and Iterator
print("--- Iterable and Iterator ---")
lst = [1, 2, 3, 4, 5]
it = iter(lst)                  # creates an iterator from the iterable

print("Type of lst :", type(lst))
print("Type of it  :", type(it))

print(next(it))
print(next(it))
print(next(it))

# 2. Different iterable objects
print("\n--- Different Iterables ---")
print("String     :", type(iter("Python")))
print("Tuple      :", type(iter((1, 2, 3))))
print("Set        :", type(iter({1, 2, 3})))
print("Dictionary :", type(iter({"a": 1, "b": 2})))

# 3. StopIteration
print("\n--- StopIteration ---")
small = iter([10, 20])
print(next(small))
print(next(small))
try:
    print(next(small))
except StopIteration:
    print("No more elements: StopIteration raised")

# 4. How a for loop works internally
print("\n--- for loop using iterator ---")
numbers = [1, 2, 3, 4, 5, 6]

print("Normal for loop:")
for i in numbers:
    print(i, end=" ")

print("\n\nSame loop using iter() and next():")
iterator = iter(numbers)
while True:
    try:
        i = next(iterator)
        print(i, end=" ")
    except StopIteration:
        break

# 5. Custom iterator class
print("\n\n--- Custom Iterator ---")
class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

for n in Counter(1, 5):
    print(n, end=" ")
print()