FILE_NAME = "students.txt"

def add_student():
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{age},{course}\n")

    print("Student Added Successfully!")


def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            students = file.readlines()

            if len(students) == 0:
                print("No Students Found!")
                return

            print("\n===== Student List =====")

            for student in students:
                name, age, course = student.strip().split(",")

                print(f"Name   : {name}")
                print(f"Age    : {age}")
                print(f"Course : {course}")
                print("-" * 25)

    except FileNotFoundError:
        print("No Students Found!")


def search_student():
    name_to_search = input("Enter Student Name: ")

    try:
        with open(FILE_NAME, "r") as file:
            students = file.readlines()

            for student in students:
                name, age, course = student.strip().split(",")

                if name.lower() == name_to_search.lower():
                    print("\nStudent Found!")
                    print(f"Name   : {name}")
                    print(f"Age    : {age}")
                    print(f"Course : {course}")
                    return

            print("Student Not Found!")

    except FileNotFoundError:
        print("No Students Found!")


def delete_student():
    name_to_delete = input("Enter Student Name: ")

    try:
        with open(FILE_NAME, "r") as file:
            students = file.readlines()

        found = False

        with open(FILE_NAME, "w") as file:
            for student in students:
                name, age, course = student.strip().split(",")

                if name.lower() != name_to_delete.lower():
                    file.write(student)
                else:
                    found = True

        if found:
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")

    except FileNotFoundError:
        print("No Students Found!")


while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

import os
print(os.getcwd())