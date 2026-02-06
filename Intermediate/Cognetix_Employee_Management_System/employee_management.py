import sqlite3
import re

DB_NAME = "employee.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            emp_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL,
            salary REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)


def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ").strip()
        email = input("Enter Email: ").strip()
        department = input("Enter Department: ").strip()
        salary = float(input("Enter Salary: "))

        if not name or not email or not department:
            print("All fields are required.")
            return

        if not is_valid_email(email):
            print("Invalid email format.")
            return

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
            (emp_id, name, email, department, salary)
        )
        conn.commit()
        conn.close()
        print("Employee added successfully.")

    except sqlite3.IntegrityError:
        print("Employee ID or Email already exists.")
    except ValueError:
        print("Invalid input type.")


def view_employees():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    records = cursor.fetchall()
    conn.close()

    if not records:
        print("No employee records found.")
        return

    print("\n--- Employee Records ---")
    for emp in records:
        print(f"ID: {emp[0]}, Name: {emp[1]}, Email: {emp[2]}, Dept: {emp[3]}, Salary: {emp[4]}")


def update_employee():
    try:
        emp_id = int(input("Enter Employee ID to update: "))
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM employees WHERE emp_id = ?", (emp_id,))
        if not cursor.fetchone():
            print("Employee not found.")
            conn.close()
            return

        name = input("Enter New Name: ").strip()
        email = input("Enter New Email: ").strip()
        department = input("Enter New Department: ").strip()
        salary = float(input("Enter New Salary: "))

        if not is_valid_email(email):
            print("Invalid email format.")
            conn.close()
            return

        cursor.execute("""
            UPDATE employees
            SET name = ?, email = ?, department = ?, salary = ?
            WHERE emp_id = ?
        """, (name, email, department, salary, emp_id))

        conn.commit()
        conn.close()
        print("Employee updated successfully.")

    except ValueError:
        print("Invalid input.")
    except sqlite3.IntegrityError:
        print("Email already exists.")


def delete_employee():
    try:
        emp_id = int(input("Enter Employee ID to delete: "))
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM employees WHERE emp_id = ?", (emp_id,))
        if not cursor.fetchone():
            print("Employee not found.")
            conn.close()
            return

        cursor.execute("DELETE FROM employees WHERE emp_id = ?", (emp_id,))
        conn.commit()
        conn.close()
        print("Employee deleted successfully.")

    except ValueError:
        print("Invalid input.")


def main():
    create_table()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("Exiting Employee Management System.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
