import sys

# Demonstration 1: Multiple references
a = 10
b = a
print(a)
print(b)
print(id(a))
print(id(b))

# Demonstration 2: Reassigning a variable
a = 10
b = a
a = 50
print(a)  # 50
print(b)  # 10

# Demonstration 3: Mutable objects
list1 = [10, 20, 30]
list2 = list1
list2.append(40)
print("list1:", list1)
print("list2:", list2)

# Demonstration 4: Immutable objects (integers)
x = 10
y = x
x = x + 5
print(x)  # 15
print(y)  # 10

# Object size in bytes (shallow size, not referenced elements)
size_check = [10, 20, 30]
print(sys.getsizeof(size_check))