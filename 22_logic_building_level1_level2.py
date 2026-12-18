# 11. Practical logic-building programs using functions

#  Level 1 - Basic logic 
# Program 1: Even or odd
def check_even_odd(num):
    return "Even" if num % 2 == 0 else "Odd"

# Program 2: Greatest of three numbers
def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c

# Program 3: Prime number
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# Program 4: Palindrome number
def is_palindrome(num):
    original = num
    reverse = 0
    temp = abs(num)
    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp //= 10
    return reverse == original

# Program 5: Armstrong number
def is_armstrong(num):
    original = num
    digits = len(str(abs(num)))
    total = 0
    temp = abs(num)
    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10
    return total == original

#  Level 2 - Intermediate logic 
# Program 6: Factorial
def factorial(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

# Program 7: Reverse a number
def reverse_number(num):
    sign = -1 if num < 0 else 1
    temp = abs(num)
    reverse = 0
    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp //= 10
    return sign * reverse

# Program 8: Sum of digits
def sum_digits(num):
    total = 0
    temp = abs(num)
    while temp > 0:
        total += temp % 10
        temp //= 10
    return total

# Program 9: Fibonacci series
def fibonacci(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series

# Program 10: Prime numbers in a range
def primes_in_range(start, end):
    return [num for num in range(start, end + 1) if is_prime(num)]

print("Even/Odd (10):", check_even_odd(10))
print("Greatest (10, 50, 30):", greatest_of_three(10, 50, 30))
print("Is prime (29):", is_prime(29))
print("Palindrome (121):", is_palindrome(121))
print("Armstrong (153):", is_armstrong(153))
print("Factorial (5):", factorial(5))
print("Reverse (12345):", reverse_number(12345))
print("Sum digits (1234):", sum_digits(1234))
print("Fibonacci (10):", fibonacci(10))
print("Primes (1..50):", primes_in_range(1, 50))