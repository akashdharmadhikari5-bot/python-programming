student = ("Rahul", 22, "Python")
print(student[0])
print(student[1])
name, age, course = student
print(name)
print(age)
print(course)

#  Extra Topic Coverage
single = ("only_one",)
print("Single tuple:", single, type(single))
print("Slice:", student[1:], "count/index:", student.count("Python"), student.index(22))
nested_t = ((1, 2), (3, 4))
print("Nested tuple:", nested_t)
temp_list = list(student)
temp_list[1] = 23
student_updated = tuple(temp_list)
print("Converted & updated:", student_updated)

#  Logic-Building Programs (1-8)
nums_t = (15, 4, 28, 15, 9, 28)
print("1. Max/Min:", max(nums_t), min(nums_t))
print("2. Count of 15:", nums_t.count(15))
print("3. Index of 28:", nums_t.index(28))

t_list = list(nums_t)
t_list[0] = 100
print("4. Updated via list:", tuple(t_list))

t1, t2 = (1, 2, 3, 4), (3, 4, 5, 6)
print("5. Common elements:", tuple(set(t1) & set(t2)))
print("6. Concatenated:", t1 + t2)
print("7. Deduplicated via set:", tuple(set(nums_t)))
print("8. Sum:", sum(nums_t))
