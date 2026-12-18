# 9. Recursive functions

# Example 1: Print numbers from 1 to 5
def display_1_to_5(num):
    if num > 5:
        return
    print(num)
    display_1_to_5(num + 1)

display_1_to_5(1)

# Example 2: Factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120

# Example 3: Fibonacci using recursion
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(7):
    print(fibonacci(i), end=" ")
print()

# Recursion assignments (1-8)
def print_1_to_n(n):
    if n <= 0:
        return
    print_1_to_n(n - 1)
    print(n, end=" ")

def print_n_to_1(n):
    if n <= 0:
        return
    print(n, end=" ")
    print_n_to_1(n - 1)

def sum_1_to_n(n):
    if n <= 0:
        return 0
    return n + sum_1_to_n(n - 1)

def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)

def sum_of_digits(n):
    n = abs(n)
    if n == 0:
        return 0
    return (n % 10) + sum_of_digits(n // 10)

def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

print_1_to_n(5)
print()
print_n_to_1(5)
print()
print("Sum 1..5:", sum_1_to_n(5))
print("2^4:", power(2, 4))
print("Digit sum 1234:", sum_of_digits(1234))
print("Reversed 'python':", reverse_string("python"))