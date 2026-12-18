# 10. Lambda functions

# Example 1: Normal vs lambda square
def square_normal(num):
    return num * num

print(square_normal(5))

square = lambda num: num * num
print(square(5))

# Example 2: Addition
add = lambda a, b: a + b
print(add(10, 20))

# Example 3: Even or odd
check = lambda num: "Even" if num % 2 == 0 else "Odd"
print(check(10))
print(check(15))

# Example 4: Using lambda with map()
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda n: n * n, numbers))
print(squares)

# Example 5: Using lambda with filter()
nums = [10, 15, 20, 25, 30, 35]
evens = list(filter(lambda n: n % 2 == 0, nums))
print(evens)

# Example 6: Sorting using lambda
students = [
    {"name": "Rahul", "marks": 75},
    {"name": "Priya", "marks": 90},
    {"name": "Amit", "marks": 65},
]
sorted_students = sorted(students, key=lambda student: student["marks"])
print(sorted_students)