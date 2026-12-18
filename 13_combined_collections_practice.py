# 1. Student marks management (List + Dictionary)
student_marks = {"Amit": [80, 85, 90], "Priya": [92, 88, 95]}
print("1. Marks:", student_marks)

# 2. Remove duplicate student names (List + Set)
raw_names = ["Amit", "Priya", "Amit", "Rahul"]
unique_names = list(set(raw_names))
print("2. Unique names:", unique_names)

# 3. Product inventory (Dictionary + List)
products = {
    "electronics": [{"name": "Mouse", "stock": 12}, {"name": "Keyboard", "stock": 5}],
}
print("3. Products:", products)

# 4. Employee records (List + Dictionary)
employees = [
    {"id": 1, "name": "Vikram", "role": "Dev"},
    {"id": 2, "name": "Meera", "role": "QA"},
]
print("4. Employees:", employees)

# 5. Contact book (Dictionary)
contacts = {"Rohan": "9000011111", "Kavya": "9000022222"}
print("5. Contacts:", contacts)

# 6. Course enrollment system (Set + Dictionary)
courses = {"Python": {"Amit", "Priya"}, "ML": {"Priya", "Dev"}}
print("6. Courses:", courses)

# 7. Shopping cart (List + Dictionary)
cart = [
    {"item": "Apple", "qty": 3, "price": 40},
    {"item": "Milk", "qty": 1, "price": 55},
]
cart_total = sum(entry["qty"] * entry["price"] for entry in cart)
print("7. Cart total:", cart_total)

# 8. Word frequency counter (Dictionary)
words = ["data", "python", "data", "ai", "python", "data"]
counter = {}
for w in words:
    counter[w] = counter.get(w, 0) + 1
print("8. Counter:", counter)

# 9. Common subjects among students (Set)
s_subs = [
    {"Math", "Python", "SQL"},
    {"Python", "SQL", "AI"},
    {"SQL", "Python", "Stats"},
]
common_subjects = set.intersection(*s_subs)
print("9. Common subjects:", common_subjects)

# 10. Student ranking system (List + Dictionary)
rankings = sorted(
    [
        {"name": "Amit", "score": 82},
        {"name": "Priya", "score": 96},
        {"name": "Rahul", "score": 89},
    ],
    key=lambda x: x["score"],
    reverse=True,
)
print("10. Rankings:", rankings)
