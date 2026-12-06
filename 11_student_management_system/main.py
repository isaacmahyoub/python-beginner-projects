# ==========================================
# Project Name: Student Management System
# ==========================================

# Project Idea:
# A simple program that allows users to
# manage student information and grades.
# Users can calculate grades, check results,
# and exit the program.

# Requirements:
# 1. Display a student management menu.
# 2. Use a while loop to repeat the menu.
# 3. Option 1: Enter student information.
#       - Ask for the student's name.
#       - Ask for the student's grade.
#       - Validate the grade (0 to 100).
#       - Display the student's name and grade.
#
# 4. Option 2: Calculate the student's result.
#       - If grade >= 90:
#           Display "Excellent"
#       - Else if grade >= 80:
#           Display "Very Good"
#       - Else if grade >= 70:
#           Display "Good"
#       - Else if grade >= 50:
#           Display "Pass"
#       - Otherwise:
#           Display "Fail"
#
# 5. Option 3: Display student information.
# 6. Option 4: Exit the program.
# 7. Display an appropriate message for invalid choices.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set choice to 0.
# 3. Set student_name to an empty string.
# 4. Set student_grade to 0.
# 5. While choice != 4:
#       Display the student management menu.
#       Ask the user to choose an operation.
#
#       If choice == 1:
#           Ask for the student's name.
#           Ask for the student's grade.
#           If grade < 0 or grade > 100:
#               Display "Invalid grade!"
#           Otherwise:
#               Store the student's information.
#               Display "Student information saved!"
#
#       Else if choice == 2:
#           If student_name is empty:
#               Display "No student information found!"
#           Otherwise:
#               Calculate and display the student's result.
#
#       Else if choice == 3:
#           If student_name is empty:
#               Display "No student information found!"
#           Otherwise:
#               Display the student's name and grade.
#
#       Else if choice == 4:
#           Display "Goodbye!"
#
#       Otherwise:
#           Display "Invalid choice!"
#
# 6. End the program.

# ==========================================
# Code:
# ==========================================

# Store student information
student_name = ""
student_grade = 0

choice = 0

# Repeat the menu
while choice != 4:

    print("\n===== Student Management System =====")
    print("1. Enter Student Information")
    print("2. Calculate Student Result")
    print("3. Display Student Information")
    print("4. Exit")

    choice = int(input("Choose an option: "))

    # Option 1: Enter student information
    if choice == 1:

        name = input("Enter student name: ")
        grade = int(input("Enter student grade: "))

        if grade < 0 or grade > 100:
            print("Invalid grade! Grade must be between 0 and 100.")

        else:
            student_name = name
            student_grade = grade
            print("Student information saved successfully!")
            print(f"Student Name: {student_name}")
            print(f"Student Grade: {student_grade}")

    # Option 2: Calculate student result
    elif choice == 2:

        if student_name == "":
            print("No student information found!")

        else:
            if student_grade >= 90:
                print("Excellent")

            elif student_grade >= 80:
                print("Very Good")

            elif student_grade >= 70:
                print("Good")

            elif student_grade >= 50:
                print("Pass")

            else:
                print("Fail")

    # Option 3: Display student information
    elif choice == 3:

        if student_name == "":
            print("No student information found!")

        else:
            print("\n===== Student Information =====")
            print(f"Student Name: {student_name}")
            print(f"Student Grade: {student_grade}")

    # Option 4: Exit
    elif choice == 4:
        print("Goodbye!")

    # Invalid choice
    else:
        print("Invalid choice! Please choose from 1 to 4.")

# ==========================================
# Testing:
# ==========================================

# Example:
# Student Name: Ahmed
# Student Grade: 85

# Expected Result:
# Very Good

# Expected Menu:
# 1. Enter Student Information
# 2. Calculate Student Result
# 3. Display Student Information
# 4. Exit
