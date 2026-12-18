# 3. Functions with parameters
def welcome_student(name):
    print("Welcome", name)


welcome_student("Rahul")
welcome_student("Priya")
welcome_student("Amit")


def add(a, b):
    result = a + b
    print("Addition:", result)


add(10, 20)
add(50, 60)


def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)


student_details("Rahul", 22, "Python Full Stack")


# Practice programs (1-8)
def add_two(a, b):
    print("Sum:", a + b)


def subtract_two(a, b):
    print("Difference:", a - b)


def rectangle_area(length, width):
    print("Rectangle Area:", length * width)


def circle_area(radius):
    print("Circle Area:", 3.14159 * radius * radius)


def simple_interest(principal, rate, time):
    print("Simple Interest:", (principal * rate * time) / 100)


def average_three(a, b, c):
    print("Average:", (a + b + c) / 3)


def employee_details(emp_id, name, role, salary):
    print(f"ID: {emp_id}, Name: {name}, Role: {role}, Salary: {salary}")


def multiplication_table(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")


add_two(12, 8)
subtract_two(20, 7)
rectangle_area(6, 4)
circle_area(5)
simple_interest(5000, 6, 2)
average_three(10, 20, 30)
employee_details(101, "Sneha", "Developer", 60000)
multiplication_table(9)
