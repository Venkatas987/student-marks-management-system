

students = {}

def add_student():
    name = input("Enter student name: ")
    marks = list(map(int, input("Enter 3 subject marks separated by space: ").split()))
    students[name] = marks
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No student records available.\n")
        return

    print("\n--- Student Records ---")
    for name, marks in students.items():
        avg = sum(marks)/len(marks)
        print(f"Name: {name}, Marks: {marks}, Average: {avg:.2f}")
    print()

def highest_score():
    if not students:
        print("No records to analyze.\n")
        return

    topper = max(students, key=lambda x: sum(students[x]))
    print(f"Topper: {topper} with total marks {sum(students[topper])}\n")

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Show Topper")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        highest_score()
    else:
        break
