# Generator 1: Countdown
def countdown(n):
    while n > 0:
        yield n
        n -= 1

print("Countdown:")
for num in countdown(5):
    print(num, end=" ")

# Generator 2: Even numbers
def even_numbers(limit):
    for i in range(2, limit + 1, 2):
        yield i

print("\n\nEven numbers:")
for num in even_numbers(10):
    print(num, end=" ")

# Using next()
print("\n\nUsing next():")
gen = countdown(3)
print(next(gen))
print(next(gen))
print(next(gen))
