students = []

def add_student():
    print("So you want to add student details:\n")
    name = input("Enter the name of the student: ")
    rollno = input("Enter the roll number: ")
    
    print("Enter the marks (type 'quit' when finished):\n")
    marks = []
    while (mark := input("Enter the marks: ")).lower() != "quit":
        marks.append(float(mark))
        
    student = {
        "name": name,
        "rollno": rollno,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No students found.\n")
        return
    for s in students:
        print(f"Name: {s['name']}, Roll No: {s['rollno']}, Marks: {s['marks']}")
    print()

def search_student():
    roll = input("Enter roll number to search: ")
    for s in students:
        if s["rollno"] == roll:
            print(f"Found -> Name: {s['name']}, Marks: {s['marks']}\n")
            return
    print("Student not found.\n")

def calculate_average():
    roll = input("Enter roll number to calculate average: ")
    for s in students:
        if s["rollno"] == roll:
            if s["marks"]:
                avg = sum(s["marks"]) / len(s["marks"])
                print(f"Average marks for {s['name']}: {avg:.2f}\n")
            else:
                print("No marks recorded for this student.\n")
            return
    print("Student not found.\n")

def menu():
    while True:
        print("Student Management System\n")
        print("1. Add student\n2. View all students\n3. Search student by roll number\n4. Calculate average marks\n5. Exit\n")
        
        choice = int(input("Enter the choice (enter just the number between 1 to 5): "))
        
        if choice < 1 or choice > 5:
            print("Invalid choice\n")
            continue
            
        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            calculate_average()
        elif choice == 5:
            print("Exiting program...")
            break

menu()
