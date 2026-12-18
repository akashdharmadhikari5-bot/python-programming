# 4. Types of arguments
# A. Positional arguments
def student_pos(name, age):
    print("Name:", name)
    print("Age:", age)


student_pos("Rahul", 22)
student_pos(22, "Rahul")  # Position changes assigned values


# B. Keyword arguments
def student_kw(name, age, city):
    print(name)
    print(age)
    print(city)


student_kw(age=22, city="Pune", name="Rahul")


# C. Default arguments
def welcome_default(name="Student"):
    print("Welcome", name)


welcome_default("Rahul")
welcome_default()


def register_student(name, course="Python Full Stack"):
    print("Student:", name)
    print("Course:", course)


register_student("Rahul")
register_student("Priya", "MERN Stack")

# Note: Non-default parameters must come before default ones:
# def student(name, age=20):  # Valid
# def student(age=20, name):  # SyntaxError


# D. Variable-length positional arguments (*args)
def add_numbers(*numbers):
    total = 0
    for num in numbers:
        total += num
    print("Total:", total)


add_numbers(10, 20)
add_numbers(10, 20, 30)
add_numbers(10, 20, 30, 40, 50)


def display_students(*names):
    for name in names:
        print(name)


display_students("Rahul", "Priya", "Amit", "Sneha")


# E. Variable-length keyword arguments (**kwargs)
def student_details_kwargs(**details):
    print(details)


student_details_kwargs(name="Rahul", age=22, city="Pune", course="Python")


def print_student_details(**details):
    for key, value in details.items():
        print(key, ":", value)


print_student_details(name="Rahul", age=22, city="Pune", course="Python")
