# 14. Functions practice assignment

# 1. Basic functions
def welcome_message():
    print("Welcome to Python Functions Practice Assignment!")

def add_two(a, b):
    return a + b

def circle_area(radius):
    return 3.14159 * radius * radius

def greatest_of_three(a, b, c):
    return max(a, b, c)

def student_info(name, course="Python", year=1):
    return {"name": name, "course": course, "year": year}

def min_max_sum(numbers):
    return min(numbers), max(numbers), sum(numbers)

# 2. Logic building
def is_even(n):
    return n % 2 == 0

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_palindrome_num(n):
    s = str(abs(n))
    return s == s[::-1]

def is_armstrong_num(n):
    s = str(abs(n))
    power = len(s)
    return sum(int(ch) ** power for ch in s) == abs(n)

def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def reverse_num(n):
    sign = -1 if n < 0 else 1
    return sign * int(str(abs(n))[::-1])

def sum_digits(n):
    return sum(int(ch) for ch in str(abs(n)))

def fibonacci_series(n):
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq

def primes_in_range(start, end):
    return [x for x in range(start, end + 1) if is_prime(x)]

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# 3. Collections with functions
def largest_element(items):
    return max(items)

def second_largest_distinct(items):
    uniq = sorted(set(items))
    return uniq[-2] if len(uniq) >= 2 else None

def unique_list(items):
    seen = []
    for x in items:
        if x not in seen:
            seen.append(x)
    return seen

def element_frequency(items):
    freq = {}
    for x in items:
        freq[x] = freq.get(x, 0) + 1
    return freq

def common_list_elements(a, b):
    return list(set(a) & set(b))

def marks_and_percentage(marks):
    total = sum(marks)
    pct = total / len(marks)
    return total, pct

def bubble_sort_copy(items):
    arr = items.copy()
    for i in range(len(arr)):
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def most_frequent_element(items):
    freq = element_frequency(items)
    return max(freq, key=freq.get)

# 4. Advanced functions
def rec_factorial(n):
    return 1 if n <= 1 else n * rec_factorial(n - 1)

def rec_fibonacci(n):
    return n if n <= 1 else rec_fibonacci(n - 1) + rec_fibonacci(n - 2)

def total_marks_args(*marks):
    return sum(marks)

def employee_details_kwargs(**details):
    for k, v in details.items():
        print(f"{k}: {v}")

square_lambda = lambda x: x * x
celsius_to_fahrenheit = lambda c: (c * 9 / 5) + 32
divisible_by_5 = lambda x: x % 5 == 0

if __name__ == "__main__":
    welcome_message()
    print("Add:", add_two(4, 6))
    print("Area:", circle_area(3))
    print("Greatest:", greatest_of_three(5, 19, 12))
    print("Student:", student_info("Riya"))
    print("Min/Max/Sum:", min_max_sum([3, 8, 1, 9]))
    print("Prime 17:", is_prime(17), "Leap 2024:", is_leap_year(2024))
    print("Rec fact 5:", rec_factorial(5), "Rec fib 6:", rec_fibonacci(6))
    print("Args sum:", total_marks_args(80, 90, 85))
    employee_details_kwargs(name="Karan", role="Engineer", city="Bengaluru")
    print(
        "Lambda map/filter:",
        list(map(square_lambda, [1, 2, 3])),
        list(map(celsius_to_fahrenheit, [0, 30])),
        list(filter(divisible_by_5, [5, 12, 15, 22])),
    )