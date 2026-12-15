import csv
import os

FILE_NAME = "students.csv"


# Initialize CSV file
def initialize_file():
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Semester", "Department"])


# Read student records
def read_students():
    initialize_file()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Save student records
def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["ID", "Name", "Semester", "Department"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


# Add student
def add_student():
    students = read_students()

    sid = input("Enter Student ID: ").strip()

    for s in students:
        if s["ID"] == sid:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()
    semester = input("Enter Semester: ").strip()
    department = input("Enter Department: ").strip()

    if not sid or not name or not semester or not department:
        print("All fields are mandatory!")
        return

    student = {
        "ID": sid,
        "Name": name,
        "Semester": semester,
        "Department": department
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# Display students
def display_students():
    students = read_students()

    if not students:
        print("No student records found!")
        return

    print("\n----- STUDENT DETAILS -----")

    for s in students:
        print("-------------------------")
        print("ID:", s["ID"])
        print("Name:", s["Name"])
        print("Semester:", s["Semester"])
        print("Department:", s["Department"])


# Search student
def search_student():
    students = read_students()

    sid = input("Enter Student ID to search: ").strip()

    for s in students:
        if s["ID"] == sid:
            print("\nStudent Found!")
            print("ID:", s["ID"])
            print("Name:", s["Name"])
            print("Semester:", s["Semester"])
            print("Department:", s["Department"])
            return

    print("Student not found!")


# Update student
def update_student():
    students = read_students()

    sid = input("Enter Student ID to update: ").strip()

    for s in students:
        if s["ID"] == sid:
            print("Current student details:")
            print(s)

            name = input("Enter New Name: ").strip()
            semester = input("Enter New Semester: ").strip()
            department = input("Enter New Department: ").strip()

            if not name or not semester or not department:
                print("All fields are mandatory!")
                return

            s["Name"] = name
            s["Semester"] = semester
            s["Department"] = department

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student():
    students = read_students()

    sid = input("Enter Student ID to delete: ").strip()

    updated_students = [
        s for s in students if s["ID"] != sid
    ]

    if len(updated_students) == len(students):
        print("Student not found!")
        return

    save_students(updated_students)

    print("Student deleted successfully!")


# Main menu
def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Program execution starts here
if __name__ == "__main__":
    initialize_file()
    main()