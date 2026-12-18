students = []


def add_student():
    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")
    marks = []
    for i in range(3):
        mark = float(input(f"Enter subject {i + 1} marks: "))
        marks.append(mark)
    student = {
        "id": student_id,
        "name": name,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully!")


def display_students():
    if len(students) == 0:
        print("No student records found")
        return
    for student in students:
        print(student)


def search_student():
    student_id = input("Enter student ID: ")
    for student in students:
        if student["id"] == student_id:
            print(student)
            return
    print("Student not found")


def update_marks():
    student_id = input("Enter student ID: ")
    for student in students:
        if student["id"] == student_id:
            marks = []
            for i in range(3):
                mark = float(input(f"Enter new subject {i + 1} marks: "))
                marks.append(mark)
            student["marks"] = marks
            print("Marks updated successfully!")
            return
    print("Student not found")


def delete_student():
    student_id = input("Enter student ID: ")
    for i in range(len(students)):
        if students[i]["id"] == student_id:
            students.pop(i)
            print("Student deleted successfully!")
            return
    print("Student not found")


def calculate_percentage():
    student_id = input("Enter student ID: ")
    for student in students:
        if student["id"] == student_id:
            total = sum(student["marks"])
            percentage = total / len(student["marks"])
            print(f"Percentage for {student['name']}: {percentage:.2f}%")
            return
    print("Student not found")


def display_passed_students():
    passed_count = 0
    for student in students:
        percentage = sum(student["marks"]) / len(student["marks"])
        if percentage >= 40:
            print(f"ID: {student['id']} | Name: {student['name']} | Percentage: {percentage:.2f}%")
            passed_count += 1
    if passed_count == 0:
        print("No passed students found")


def show_menu():
    print("\n Student Management System ")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student by ID")
    print("4. Update student marks")
    print("5. Delete student")
    print("6. Calculate student percentage")
    print("7. Display students who passed")
    print("8. Exit")


while True:
    show_menu()
    choice = input("Enter choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        calculate_percentage()
    elif choice == "7":
        display_passed_students()
    elif choice == "8":
        print("Exiting program...")
        break
    else:
        print("Invalid choice")