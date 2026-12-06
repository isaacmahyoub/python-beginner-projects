# ==========================================
# Project Name: Password Checker
# ==========================================

# Project Idea:
# A simple program that asks the user
# to enter a password and keeps asking
# until the correct password is entered.

# Requirements:
# 1. Set the correct password to "python123".
# 2. Create an attempts counter starting at 0.
# 3. Ask the user to enter a password.
# 4. Use a while loop.
# 5. If the password is incorrect:
#       Display "Incorrect password! Try again."
# 6. Count the number of attempts.
# 7. Keep asking until the correct password is entered.
# 8. Display "Access granted!"
# 9. Display the total number of attempts.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set correct_password to "python123".
# 3. Set attempts to 0.
# 4. Ask the user to enter a password.
# 5. While the entered password is incorrect:
#       Increase attempts by 1.
#       Display "Incorrect password! Try again."
#       Ask the user to enter another password.
# 6. Increase attempts by 1.
# 7. Display "Access granted!"
# 8. Display the total number of attempts.
# 9. End the program.

# ==========================================
# Code:
# ==========================================

correct_password = "python123"
attempts = 0

user_password = input("Enter your password: ")

while user_password != correct_password:

    attempts += 1

    print("Incorrect password! Try again.")

    user_password = input("Enter your password: ")

attempts += 1

print("Access granted!")
print(f"Total attempts: {attempts}")

# ==========================================
# Testing:
# ==========================================

# Correct Password: python123

# Input:
# hello
# 123456
# python
# python123

# Expected Output:
# Incorrect password! Try again.
# Incorrect password! Try again.
# Incorrect password! Try again.
# Access granted!
# Total attempts: 4
