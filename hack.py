# STUDENT MANAGEMENT SYSTEM

import os

FILENAME = "students.txt"

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    with open(FILENAME, "a") as f:
        f.write(f"{roll},{name},{marks}\n")

    print("Student added successfully.")

def view_students():
    if not os.path.exists(FILENAME):
        print("No records found.")
        return

    with open(FILENAME, "r") as f:
        print("\nRoll\tName\tMarks")
        print("-" * 30)
        for line in f:
            roll, name, marks = line.strip().split(",")
            print(f"{roll}\t{name}\t{marks}")

def search_student():
    roll_no = input("Enter Roll Number to search: ")
    found = False

    with open(FILENAME, "r") as f:
        for line in f:
            roll, name, marks = line.strip().split(",")
            if roll == roll_no:
                print("Student Found:")
                print("Name:", name)
                print("Marks:", marks)
                found = True
                break

    if not found:
        print("Student not found.")

def main():
    while True:
        print("\n1.Add Student")
        print("2.View Students")
        print("3.Search Student")
        print("4.Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")

main()
