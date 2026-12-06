
# ==============================================
# Project Name: Student Grade Evaluation System
# ==============================================

# Project Idea:
# A program that evaluates students' grades
# and determines their academic performance.

# Requirements:
# 1. Ask the user for the student's name.
# 2. Ask the user for the student's grade.
# 3. Validate that the grade is between 0 and 100.
# 4. Determine the student's evaluation.
# 5. Display the student's information and result.

# Algorithm:
# 1. Start the program.
# 2. Input the student's name.
# 3. Input the student's grade.
# 4. If the grade is invalid:
#       Display "Invalid grade!"
# 5. Else if grade >= 90:
#       result = "Excellent"
# 6. Else if grade >= 80:
#       result = "Very Good"
# 7. Else if grade >= 70:
#       result = "Good"
# 8. Else if grade >= 50:
#       result = "Pass"
# 9. Else:
#       result = "Fail"
# 10. Display the student's information.
# 11. End the program.




name = input("Enter student name: ")
grade = int(input("Enter student grade: "))

if grade < 0 or grade > 100:
    result = "Invalid grade!"

elif grade >= 90:
    result = "Excellent"

elif grade >= 80:
    result = "Very Good"

elif grade >= 70:
    result = "Good"

elif grade >= 50:
    result = "Pass"

else:
    result = "Fail"

print(f"Student Name: {name}")
print(f"Student Grade: {grade}")
print(f"Student Result: {result}")

