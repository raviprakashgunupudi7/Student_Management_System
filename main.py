from database import create_table
import student

def menu():
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

create_table()

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        age = int(input("Age: "))
        course = input("Course: ")
        email = input("Email: ")
        student.add_student(name, age, course, email)

    elif choice == "2":
        student.view_students()

    elif choice == "3":
        sid = int(input("Student ID: "))
        course = input("New Course: ")
        student.update_student(sid, course)

    elif choice == "4":
        sid = int(input("Student ID: "))
        student.delete_student(sid)

    elif choice == "5":
        print("👋 Exiting...")
        break

    else:
        print("❌ Invalid choice")
