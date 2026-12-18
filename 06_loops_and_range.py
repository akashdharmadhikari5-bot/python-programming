# A. for loop
for i in range(1, 6):
    print(i)

# B. while loop
i = 1
while i <= 5:
    print(i)
    i = i + 1

# C. break statement
for i in range(1, 11):
    if i == 5:
        break
    print(i)

# D. continue statement
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# E. pass statement
for i in range(1, 6):
    if i == 3:
        pass
    print(i)

# The range() Function
for i in range(5):
    print(i)

for i in range(1, 6):
    print(i)

for i in range(1, 11, 2):
    print(i)

for i in range(10, 0, -1):
    print(i)

for i in range(2, 21, 2):
    print(i)

num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)