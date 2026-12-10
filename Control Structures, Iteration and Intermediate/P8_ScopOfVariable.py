# 1. Local variable
print("--- Local Variable ---")
def local_demo():
    x = 10                      # local variable, exists only inside this function
    print("Inside function, x =", x)

local_demo()
# print(x)  -> this would give NameError, because x is local to local_demo()

# 2. Global variable
name = "HJ"                     # global variable

def read_global():
    print("Reading global inside function:", name)

def shadow_demo():
    name = "Local HJ"           # creates a NEW local variable
    print("Local variable inside function:", name)

def modify_global():
    global name                 # use the global variable
    name = "PG"
    print("Global changed inside function:", name)

print("\n--- Global Variable ---")
print("Before:", name)
read_global()
shadow_demo()
print("After shadow_demo (unchanged):", name)
modify_global()
print("After modify_global:", name)

# 3. Nonlocal variable
print("\n--- Nonlocal Variable ---")
def outer():
    count = 0                   # variable of the outer function

    def inner():
        nonlocal count          # use the variable of the outer function
        count = count + 1
        print("Inner counter:", count)

    inner()
    inner()
    print("Outer counter:", count)

outer()