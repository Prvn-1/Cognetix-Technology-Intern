import csv
import os

FILE_NAME = "students.csv"


def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["student_id", "name", "age", "course"])


def read_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        return list(reader)


def write_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["student_id", "name", "age", "course"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = read_students()

    student_id = input("Enter Student ID: ").strip()
    for student in students:
        if student["student_id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    course = input("Enter Course: ").strip()

    if not student_id or not name or not age or not course:
        print("Invalid input. All fields are required.")
        return

    students.append({
        "student_id": student_id,
        "name": name,
        "age": age,
        "course": course
    })

    write_students(students)
    print("Student added successfully.")


def search_student():
    students = read_students()
    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["student_id"] == student_id:
            print("\nStudent Found:")
            print(f"ID     : {student['student_id']}")
            print(f"Name   : {student['name']}")
            print(f"Age    : {student['age']}")
            print(f"Course : {student['course']}")
            return

    print("Student not found.")


def delete_student():
    students = read_students()
    student_id = input("Enter Student ID to delete: ").strip()

    updated_students = [s for s in students if s["student_id"] != student_id]

    if len(updated_students) == len(students):
        print("Student ID not found.")
    else:
        write_students(updated_students)
        print("Student deleted successfully.")


def main():
    initialize_file()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("Exiting Student Management System.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
