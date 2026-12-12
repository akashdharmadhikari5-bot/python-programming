# if and else

Age = 20
if Age > 18:
    print("Adult")
else:
    print("Minor")

# if and elif ladder

marks = 40
if marks >= 0 and marks <= 100:
    if marks < 35:
        print("Fail")
    elif marks >= 35 and marks < 60:
        print("Pass with second class")
    elif marks >= 60 and marks < 75:
        print("Pass with first class")
    else:
        print("Pass with Disti...")
else:
    print("Invalid marks")

# for loop

for i in range(1, 6):
    print(i)

#  for loop - Multiplication table

# Table of 2

for i in range(1, 11):
    print(f"2 *  {i}   =  {2*i}")

# Table of 3

for i in range(1, 11):
    print(f"3 *  {i}   =  {3*i}")

# Practical real- world example: ATM withdrawal

balance = 10000
withdraw = 3000
if withdraw > 0:
    if withdraw <= balance:
        balance = balance - withdraw
        print("Withdraw Successful")
        print("Remaining Balance:", balance)
    else:
        print("Insufficent Balance")
else:
    print("Invalid Amount")

#  Reverse range

for i in range(10, 0, -1):
    print(i)

# Print odd numbers

for i in range(1, 10, 2):
    print(i)

# Print even numbers

for i in range(2, 10, 2):
    print(i)

# Nested Loops

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
        
# Pattern 1: Square star pattern

for i in range(4):
    for j in range(4):
        print("*", end=" ")
    print()

# Pattern 2: Right triangle star pattern

for i i range(1, 6):
    for j in range(i):
        print("*", end=" ")
        print()