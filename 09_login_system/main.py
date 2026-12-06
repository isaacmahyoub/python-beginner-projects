# ==========================================
# Project Name: Login System
# ==========================================

# Project Idea:
# A simple login system that asks the user
# to enter a username and password.
# The program keeps asking until both
# credentials are correct.

# Requirements:
# 1. Set the correct username to "admin".
# 2. Set the correct password to "1234".
# 3. Create an attempts counter starting at 0.
# 4. Ask the user to enter a username.
# 5. Ask the user to enter a password.
# 6. Use a while loop.
# 7. Check whether both credentials are correct.
# 8. If the credentials are incorrect:
#       Display "Invalid username or password!"
#       Increase the attempts counter.
#       Ask the user to try again.
# 9. If the credentials are correct:
#       Display "Login successful!"
# 10. Display the total number of attempts.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set correct_username to "admin".
# 3. Set correct_password to "1234".
# 4. Set attempts to 0.
# 5. Ask the user to enter a username.
# 6. Ask the user to enter a password.
# 7. While username != correct_username
#    OR password != correct_password:
#       Increase attempts by 1.
#       Display "Invalid username or password!"
#       Ask the user to enter the username again.
#       Ask the user to enter the password again.
# 8. Increase attempts by 1.
# 9. Display "Login successful!"
# 10. Display the total number of attempts.
# 11. End the program.

# ==========================================
# Code:
# ==========================================

correct_username = "admin"
correct_password = "1234"
attempts = 0

username = input("Enter Username: ")
password = input("Enter Password: ")

while username != correct_username or password != correct_password:
    attempts += 1

    print("Invalid username or password!")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

attempts += 1

print("Login successful!")
print(f"The total number of attempts: {attempts}")

# ==========================================
# Testing:
# ==========================================

# Correct Username: admin
# Correct Password: 1234

# Test 1:
# Username: user
# Password: 1111
# Expected: Invalid username or password!

# Test 2:
# Username: admin
# Password: 1234
# Expected: Login successful!
# Total attempts: 2
