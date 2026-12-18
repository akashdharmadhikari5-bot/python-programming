# 6. Scope of variables - Local and Global

# A. Local variable
def display_local():
    message = "Hello Python"
    print(message)

display_local()
# Accessing `message` outside `display_local()` raises a NameError.

# B. Global variable
name = "Rahul"

def display_global():
    print(name)

display_global()
print(name)

# C. Local and global variables with the same name
def display_shadowed():
    name = "Priya"
    print("Inside:", name)

display_shadowed()
print("Outside:", name)

# D. Using the global keyword
count = 10

def update():
    global count
    count = 20

update()
print(count)  # 20