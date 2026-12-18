# 7. Passing lists, tuples, sets and dictionaries to functions

# A. Passing a list
def display_numbers(numbers):
    for num in numbers:
        print(num)

my_list = [10, 20, 30, 40]
display_numbers(my_list)

# B. Calculate sum using a function
def calculate_total(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

marks = [70, 80, 90, 85]
print(calculate_total(marks))

# C. Find even numbers from a list
def find_even(numbers):
    even_numbers = []
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers

numbers = [10, 15, 20, 25, 30, 35]
print(find_even(numbers))

# D. Passing a dictionary
def display_student(student):
    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Marks:", student["marks"])

student = {"name": "Rahul", "age": 22, "marks": 85}
display_student(student)

# E. Modifying a list inside a function (mutable reference)
def add_number(numbers):
    numbers.append(100)

values = [10, 20, 30]
add_number(values)
print(values)  # [10, 20, 30, 100]

# Contrast: Immutable integer parameter does not change caller variable
def change_value(number):
    number = 100

x = 10
change_value(x)
print(x)  # 10

# 8. Function calling another function

# Example 1: Calculate area and display result
def calculate_area(length, width):
    return length * width

def display_area():
    area = calculate_area(10, 5)
    print("Area:", area)

display_area()

# Example 2: Student result system
def calculate_total_marks(m1, m2, m3):
    return m1 + m2 + m3

def calculate_percentage(total):
    return total / 3

def check_result(percentage):
    if percentage >= 40:
        return "Pass"
    return "Fail"

def student_result():
    name = input("Enter student name: ")
    m1 = int(input("Enter subject 1 marks: "))
    m2 = int(input("Enter subject 2 marks: "))
    m3 = int(input("Enter subject 3 marks: "))
    total = calculate_total_marks(m1, m2, m3)
    percentage = calculate_percentage(total)
    result = check_result(percentage)
    print("\nStudent:", name)
    print("Total:", total)
    print("Percentage:", percentage)
    print("Result:", result)

# Uncomment to run interactive result system:
# student_result()