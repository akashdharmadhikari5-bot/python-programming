# Nested Loops
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

print()

# Pattern 1: Square star pattern
for i in range(4):
    for j in range(4):
        print("*", end=" ")
    print()

print()

# Pattern 2: Right triangle star pattern
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()

print()

# Pattern 3: Inverted right triangle
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

print()

# Pattern 4: Number triangle
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print()

# Pattern 5: Same number triangle
for i in range(1, 6):
    for j in range(i):
        print(i, end=" ")
    print()

print()

# Pattern 6: Inverted number triangle
for i in range(5, 0, -1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print()

# Pattern 7: Pyramid star pattern
rows = 5
for i in range(1, rows + 1):
    for j in range(rows - i):
        print(" ", end=" ")
    for k in range(2 * i - 1):
        print("*", end=" ")
    print()

print()

# Pattern 8: Diamond pattern
rows = 5
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    print("*" * (2 * i - 1))
for i in range(rows - 1, 0, -1):
    print(" " * (rows - i), end="")
    print("*" * (2 * i - 1))

print()

# Pattern 9: Floyd's Triangle
num = 1
for i in range(1, 6):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

print()

# Pattern 10: Alphabet pattern
for i in range(1, 6):
    for j in range(i):
        print(chr(65 + j), end=" ")
    print()