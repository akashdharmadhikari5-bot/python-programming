# A. Numeric data types
age = 25
marks = 90
quantity = -10
print(type(age))

num_price = 99.50
num_percentage = 85.75
print(type(num_price))

num = 10 + 5j
print(num)
print(type(num))

# B. String (str) & string operations
person_name = "Rahul"
city = "Pune"
print(person_name)
print(type(person_name))

first_name = "Rahul"
last_name = "Patil"
print(first_name + " " + last_name)
print(first_name * 3)
print(len(first_name))
print(first_name.upper())
print(first_name.lower())

# C. Boolean (bool)
is_login = True
is_admin = False
print(type(is_login))

# D. Sequence data types
# 1. List (ordered, mutable)
fruits = ["Apple", "Banana", "Mango"]
print(fruits[0])
fruits.append("Orange")
print(fruits)

# 2. Tuple (ordered, immutable)
colors = ("Red", "Green", "Blue")
print(colors[0])
print(colors)

# 3. Range
numbers = range(1, 6)
print(list(numbers))

# E. Set (unordered, unique values)
unique_numbers = {10, 20, 30, 10, 20}
print(unique_numbers)

# F. Dictionary (key-value pairs)
student = {
    "name": "Rahul",
    "age": 22,
    "course": "Python",
}
print(student["name"])
print(student["age"])

# G. NoneType
result = None
print(result)
print(type(result))

# Practical Exercise: One Variable of Every Data Type
v_int = 100
v_float = 10.5
v_complex = 10 + 5j
v_str = "Python"
v_bool = True
v_list = [10, 20, 30]
v_tuple = (10, 20, 30)
v_set = {10, 20, 30}
v_dict = {"name": "Amit"}
v_none = None

for val in (
    v_int,
    v_float,
    v_complex,
    v_str,
    v_bool,
    v_list,
    v_tuple,
    v_set,
    v_dict,
    v_none,
):
    print(val, "->", type(val))