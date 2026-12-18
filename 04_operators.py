# A. Arithmetic operators
a = 10
b = 3
print(a + b)   # 13
print(a - b)   # 7
print(a * b)   # 30
print(a / b)   # 3.3333333333333335
print(a // b)  # 3 (floor division)
print(a % b)   # 1 (modulus / remainder)
print(a ** b)  # 1000 (power)

# B. Comparison operators
c = 10
d = 20
print(c == d)
print(c != d)
print(c > d)
print(c < d)
print(c >= d)
print(c <= d)

# C. Assignment operators
x = 10
x += 5   # 15
print(x)
x -= 3   # 12
print(x)
x *= 2   # 24
print(x)
x /= 4   # 6.0
print(x)

# D. Logical operators
age = 25
has_license = True
print(age >= 18 and has_license)
print(age < 18 or has_license)
print(not has_license)

# E. Membership operators
fruits = ["Apple", "Banana", "Mango"]
print("Apple" in fruits)
print("Orange" not in fruits)

# F. Identity operators
list_a = [10, 20]
list_b = list_a
list_c = [10, 20]
print(list_a is list_b)  # True (same object)
print(list_a is list_c)  # False (different objects)
print(list_a == list_c)  # True (same values)

# G. Bitwise operators
bit_a = 5  # 0101
bit_b = 3  # 0011
print(bit_a & bit_b)   # 1 (AND)
print(bit_a | bit_b)   # 7 (OR)
print(bit_a ^ bit_b)   # 6 (XOR)
print(~bit_a)          # -6 (NOT)
print(bit_a << 1)      # 10 (left shift)
print(bit_a >> 1)      # 2 (right shift)