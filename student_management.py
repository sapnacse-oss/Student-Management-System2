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


if __name__ == "__main__":
    initialize_file()
    add_student()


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
    
