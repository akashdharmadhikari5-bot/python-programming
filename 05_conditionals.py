# A. if statement
marks = 75
if marks >= 40:
    print("Student Passed")

# B. if-else statement
marks = 30
if marks >= 40:
    print("Pass")
else:
    print("Fail")

# C. if-elif-else statement
marks = 85
if marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")

# D. Nested if
username = "admin"
password = "12345"
if username == "admin":
    if password == "12345":
        print("Login Successful")
    else:
        print("Invalid Password")
else:
    print("Invalid Username")

# Practical real-world example: ATM withdrawal
balance = 10000
withdraw = 3000
if withdraw > 0:
    if withdraw <= balance:
        balance = balance - withdraw
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance")
else:
    print("Invalid Amount")