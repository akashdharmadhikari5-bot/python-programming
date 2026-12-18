#  Basic Programming 
a, b = 10, 20
a, b = b, a
print("Swapped:", a, b)

length, width = 8, 5
print("Area:", length * width)

principal, rate, time = 1000, 5, 2
simple_interest = (principal * rate * time) / 100
print("Simple Interest:", simple_interest)

celsius = 30
fahrenheit = (celsius * 9 / 5) + 32
print("Fahrenheit:", fahrenheit)

marks = [80, 85, 90, 75, 88]
print("Average:", sum(marks) / len(marks))

n = 7
print("Even" if n % 2 == 0 else "Odd")

#  Conditional Statements 
x, y, z = 12, 45, 29
if x >= y and x >= z:
    greatest = x
elif y >= x and y >= z:
    greatest = y
else:
    greatest = z
print("Greatest:", greatest)

year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print("Leap year" if is_leap else "Not a leap year")

num = -4
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

score = 82
if score >= 90:
    grade = "A+"
elif score >= 75:
    grade = "A"
elif score >= 60:
    grade = "B"
elif score >= 40:
    grade = "C"
else:
    grade = "Fail"
print("Grade:", grade)

user, pwd = "admin", "1234"
if user == "admin" and pwd == "1234":
    print("Login successful")
else:
    print("Invalid credentials")

val = 55
if val % 5 == 0 and val % 11 == 0:
    print("Divisible by 5 and 11")
else:
    print("Not divisible by both 5 and 11")

#  Level 3: Loops and range 
for i in range(1, 101):
    print(i, end=" ")
print()

for i in range(2, 101, 2):
    print(i, end=" ")
print()

n = 10
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)

table_of = 7
for i in range(1, 11):
    print(f"{table_of} x {i} = {table_of * i}")

fact_n = 5
factorial = 1
for i in range(1, fact_n + 1):
    factorial *= i
print("Factorial:", factorial)

num = 12345
temp = num
reversed_num = 0
while temp > 0:
    reversed_num = reversed_num * 10 + (temp % 10)
    temp //= 10
print("Reversed:", reversed_num)

num = 98765
count = 0 if num != 0 else 1
temp = abs(num)
while temp > 0:
    count += 1
    temp //= 10
print("Digit count:", count)

candidate = 29
if candidate <= 1:
    is_prime = False
else:
    is_prime = True
    for i in range(2, int(candidate ** 0.5) + 1):
        if candidate % i == 0:
            is_prime = False
            break
print("Prime" if is_prime else "Not prime")

pal_num = 1221
temp = pal_num
rev = 0
while temp > 0:
    rev = rev * 10 + (temp % 10)
    temp //= 10
print("Palindrome" if rev == pal_num else "Not a palindrome")