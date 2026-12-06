# ==========================================
# Project Name: Guessing Game Attempts Counter
# ==========================================

# Project Idea:
# A guessing game that asks the user to guess
# a secret number and counts the number
# of attempts needed to guess it correctly.

# Requirements:
# 1. Set a secret number to 7.
# 2. Create an attempts counter starting at 0.
# 3. Ask the user to enter a guess.
# 4. Use a while loop.
# 5. Count each guessing attempt.
# 6. If the guess is greater than the secret number:
#       Display "Too high!"
# 7. If the guess is smaller than the secret number:
#       Display "Too low!"
# 8. Keep asking until the guess is correct.
# 9. Display the number of attempts.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set secret_number to 7.
# 3. Set attempts to 0.
# 4. Ask the user to enter a guess.
# 5. While guess != secret_number:
#       Increase attempts by 1.
#       If guess > secret_number:
#           Display "Too high!"
#       Else if guess < secret_number:
#           Display "Too low!"
#       Ask the user to enter another guess.
# 6. Increase attempts by 1.
# 7. Display "Congratulations! Correct guess."
# 8. Display the total number of attempts.
# 9. End the program.

# ==========================================
# Code:
# ==========================================

secret_number = 7
attempts = 0

guess = int(input("Enter your guess: "))

while guess != secret_number:

    attempts += 1

    if guess > secret_number:
        print("Too high!")

    elif guess < secret_number:
        print("Too low!")

    guess = int(input("Try again: "))

attempts += 1

print("Congratulations! Correct guess!")
print(f"Total attempts: {attempts}")

# ==========================================
# Testing:
# ==========================================

# Secret Number: 7

# Input:
# 10
# 3
# 5
# 7

# Expected Output:
# Too high!
# Too low!
# Too low!
# Congratulations! Correct guess!
# Total attempts: 4
