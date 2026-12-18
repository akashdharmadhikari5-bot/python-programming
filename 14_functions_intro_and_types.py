# 1. Introduction to functions
def welcome():
    print("Welcome to Python")


welcome()
welcome()
welcome()


def greet():
    print("Hello Students!")
    print("Welcome to Python Programming")


greet()


# Practice (1-5)
def print_name():
    print("Akash")


def print_institute():
    print("Atharv Dange KIT")


def print_welcome_message():
    print("Welcome to the Python bootcamp!")


def print_1_to_10():
    for i in range(1, 11):
        print(i, end=" ")
    print()


def print_table_of_25():
    for i in range(1, 11):
        print(f"25 x {i} = {25 * i}")


print_name()
print_institute()
print_welcome_message()
print_1_to_10()
print_table_of_25()

# 2. Types of functions
# A. Built-in functions
print("Hello")
numbers = [10, 20, 30, 40]
print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers, reverse=True))
print(abs(-42))
print(round(3.14159, 2))
print(type(numbers))
print(int("25"), float("3.5"), str(100))
print(list(range(1, 6)))


# B. User-defined functions
def calculate_square():
    number = 5
    print(number * number)


calculate_square()










