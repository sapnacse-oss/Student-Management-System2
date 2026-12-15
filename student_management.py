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