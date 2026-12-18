# 5. Return statement vs print statement

# Example 1: Using print() only (returns None)
def add_print_only(a, b):
    result = a + b
    print(result)

add_print_only(10, 20)
answer = add_print_only(10, 20)
print("Answer:", answer)  # None

# Example 2: Using return
def add(a, b):
    result = a + b
    return result

answer = add(10, 20)
print("Answer:", answer)  # 30

# Example 3: Reusing returned values
def multiply(a, b):
    return a * b

result1 = add(10, 20)
result2 = multiply(result1, 5)
print(result2)  # 150

# Example 4: Return multiple values (packed as a tuple)
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    return addition, subtraction, multiplication

x, y, z = calculate(20, 10)
print("Addition:", x)
print("Subtraction:", y)
print("Multiplication:", z)

# Practice (1-7)
def square(n):
    return n * n

def cube(n):
    return n * n * n

def largest_of_two(a, b):
    return a if a >= b else b

def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c

def sum_and_average_three(a, b, c):
    total = a + b + c
    return total, total / 3

def even_or_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print("Square:", square(4))
print("Cube:", cube(3))
print("Largest of 2:", largest_of_two(12, 25))
print("Largest of 3:", largest_of_three(12, 45, 29))
print("Sum & Avg:", sum_and_average_three(10, 20, 30))
print("Even/Odd:", even_or_odd(7))
print("Factorial:", factorial(5))