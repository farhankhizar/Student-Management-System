"""
=============================================================================
Project Name : Student Management System
Description  : A menu-driven Student Management System that stores student
               records in a JSON file. Supports adding, viewing, searching,
               updating, and deleting students.
Author       : Farhan Khizar
Language     : Python 3
=============================================================================
"""

import json
import os

# File where student data is stored
DATA_FILE = "students.json"


# Load data
def load_students():
    # Create file if missing
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as file:
            json.dump([], file)
        return []

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            return data
    except (json.JSONDecodeError, ValueError):
        # File empty or corrupted
        print("Warning: Data file was empty or corrupted. Starting with an empty record.")
        return []


# Save data
def save_students(students):
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


# Menu
def display_menu():
    print("\n==================================")
    print(" STUDENT MANAGEMENT SYSTEM")
    print("==================================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Total Students")
    print("7. Exit")
    print("==================================")


# Check duplicate roll number
def roll_number_exists(students, roll_number):
    for student in students:
        if student["roll_number"] == roll_number:
            return True
    return False


# Add student
def add_student(students):
    print("\n--- Add Student ---")

    # Roll number validation
    try:
        roll_number = int(input("Enter Roll Number: "))
    except ValueError:
        print("Error: Roll number must be a number.")
        return

    if roll_number_exists(students, roll_number):
        print("Error: Roll number already exists.")
        return

    # Name validation
    name = input("Enter Name: ").strip()
    if name == "":
        print("Error: Name cannot be empty.")
        return

    # Age validation
    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Error: Age must be a number.")
        return

    if age < 3 or age > 100:
        print("Error: Age must be between 3 and 100.")
        return

    # Marks validation
    try:
        marks = float(input("Enter Marks: "))
    except ValueError:
        print("Error: Marks must be a number.")
        return

    if marks < 0 or marks > 100:
        print("Error: Marks must be between 0 and 100.")
        return

    # New student record
    student = {
        "roll_number": roll_number,
        "name": name,
        "age": age,
        "marks": marks,
    }

    students.append(student)
    save_students(students)
    print(f"Student '{name}' added successfully.")


# View students
def view_students(students):
    print("\n--- All Students ---")

    if len(students) == 0:
        print("No students found.")
        return

    print(f"{'Roll No':<10}{'Name':<20}{'Age':<8}{'Marks':<8}")
    print("-" * 46)

    for student in students:
        print(f"{student['roll_number']:<10}{student['name']:<20}"
              f"{student['age']:<8}{student['marks']:<8.2f}")


# Search student
def search_student(students):
    print("\n--- Search Student ---")

    try:
        roll_number = int(input("Enter Roll Number to search: "))
    except ValueError:
        print("Error: Roll number must be a number.")
        return

    for student in students:
        if student["roll_number"] == roll_number:
            print("\nStudent Found:")
            print(f"Roll Number : {student['roll_number']}")
            print(f"Name        : {student['name']}")
            print(f"Age         : {student['age']}")
            print(f"Marks       : {student['marks']:.2f}")
            return

    print("Error: Student not found.")


# Update student
def update_student(students):
    print("\n--- Update Student ---")

    try:
        roll_number = int(input("Enter Roll Number to update: "))
    except ValueError:
        print("Error: Roll number must be a number.")
        return

    for student in students:
        if student["roll_number"] == roll_number:
            print("Leave a field blank to keep it unchanged.")

            # Update name
            new_name = input(f"Name [{student['name']}]: ").strip()
            if new_name != "":
                student["name"] = new_name

            # Update age
            new_age = input(f"Age [{student['age']}]: ").strip()
            if new_age != "":
                try:
                    new_age = int(new_age)
                    if new_age < 3 or new_age > 100:
                        print("Error: Age must be between 3 and 100. Skipped.")
                    else:
                        student["age"] = new_age
                except ValueError:
                    print("Error: Age must be a number. Skipped.")

            # Update marks
            new_marks = input(f"Marks [{student['marks']}]: ").strip()
            if new_marks != "":
                try:
                    new_marks = float(new_marks)
                    if new_marks < 0 or new_marks > 100:
                        print("Error: Marks must be between 0 and 100. Skipped.")
                    else:
                        student["marks"] = new_marks
                except ValueError:
                    print("Error: Marks must be a number. Skipped.")

            save_students(students)
            print("Student updated successfully.")
            return

    print("Error: Student not found.")


# Delete student
def delete_student(students):
    print("\n--- Delete Student ---")

    try:
        roll_number = int(input("Enter Roll Number to delete: "))
    except ValueError:
        print("Error: Roll number must be a number.")
        return

    for student in students:
        if student["roll_number"] == roll_number:
            confirm = input(f"Delete '{student['name']}'? (y/n): ").strip().lower()
            if confirm == "y":
                students.remove(student)
                save_students(students)
                print("Student deleted successfully.")
            else:
                print("Delete cancelled.")
            return

    print("Error: Student not found.")


# Total students
def total_students(students):
    print(f"\nTotal Students: {len(students)}")


# Main
def main():
    students = load_students()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            total_students(students)
        elif choice == "7":
            print("\nExiting Student Management System. Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
