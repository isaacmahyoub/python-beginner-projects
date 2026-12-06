# ==========================================
# Project Name: Number Guessing Game
# ==========================================

# Project Idea:
# A guessing game where the user tries
# to guess a secret number.

# Requirements:
# 1. Set a secret number to 7.
# 2. Ask the user to enter a guess.
# 3. Use a while loop.
# 4. If the guess is greater than the secret number:
#       Display "Too high!"
# 5. If the guess is smaller than the secret number:
#       Display "Too low!"
# 6. If the guess is correct:
#       Display "Congratulations!"
# 7. Keep asking until the user guesses correctly.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set secret_number to 7.
# 3. Ask the user to enter a guess.
# 4. While guess != secret_number:
#       If guess > secret_number:
#           Display "Too high!"
#       Else if guess < secret_number:
#           Display "Too low!"
#       Ask the user to enter another guess.
# 5. Display "Congratulations! Correct guess."
# 6. End the program.

# ==========================================
# Code:
# ==========================================

secret_number = 7
guess = int(input("Enter your guess: "))

while guess != secret_number:

    if guess > secret_number:
        print("Too high!")

    elif guess < secret_number:
        print("Too low!")

    guess = int(input("Try again: "))

print("Congratulations! Correct guess!")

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
