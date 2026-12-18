student = {
    "name": "Rahul",
    "age": 22,
    "course": "Python",
    "marks": 85,
}
print(student["name"])
student["marks"] = 90  # Update
student["city"] = "Pune"  # Add
for key, value in student.items():
    print(key, ":", value)

#  Extra Topic Coverage
print("get:", student.get("grade", "N/A"))
print(
    "keys/values/items:",
    list(student.keys()),
    list(student.values()),
    list(student.items()),
)
student.update({"age": 23, "grade": "A"})
removed_val = student.pop("city")
print("Popped city:", removed_val)
nested_dict = {"s1": {"name": "Amit", "marks": 91}, "s2": {"name": "Riya", "marks": 95}}
dict_comp = {k: v["marks"] for k, v in nested_dict.items()}
print("Dict comprehension:", dict_comp)

#  Logic-Building Programs (1-12)
# 1. Student record
record = {"id": 101, "name": "Ananya", "marks": 88}
print("1. Record:", record)

# 2. Student with highest marks
students_marks = {"Amit": 78, "Priya": 94, "Rahul": 85}
top_student = max(students_marks, key=students_marks.get)
print("2. Top student:", top_student, students_marks[top_student])

# 3. Average marks
print("3. Average marks:", sum(students_marks.values()) / len(students_marks))

# 4. Word frequency in a sentence
sentence = "python is fun and python is powerful"
word_freq = {}
for w in sentence.split():
    word_freq[w] = word_freq.get(w, 0) + 1
print("4. Word freq:", word_freq)

# 5. Character frequency in a string
text = "mississippi"
char_freq = {}
for ch in text:
    char_freq[ch] = char_freq.get(ch, 0) + 1
print("5. Char freq:", char_freq)

# 6. Merge two dictionaries
d1, d2 = {"a": 1, "b": 2}, {"b": 3, "c": 4}
print("6. Merged:", {**d1, **d2})

# 7. Common keys
print("7. Common keys:", set(d1.keys()) & set(d2.keys()))

# 8. Sort dictionary by values
sorted_by_val = dict(sorted(students_marks.items(), key=lambda item: item[1]))
print("8. Sorted by values:", sorted_by_val)

# 9. Phone book
phone_book = {"Rahul": "9876543210", "Priya": "9123456780"}
phone_book["Amit"] = "9988776655"
print("9. Phone book:", phone_book)

# 10. Product inventory
inventory = {"pen": {"qty": 50, "price": 10}, "notebook": {"qty": 20, "price": 60}}
print("10. Inventory:", inventory)

# 11. List of dictionaries
records_list = [{"name": "Amit", "marks": 80}, {"name": "Neha", "marks": 92}]
print("11. Records list:", records_list)

# 12. Group students by course
enrollments = [("Amit", "Python"), ("Priya", "SQL"), ("Rahul", "Python")]
grouped = {}
for name, course in enrollments:
    grouped.setdefault(course, []).append(name)
print("12. Grouped by course:", grouped)
