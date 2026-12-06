# ==========================================
# Project Name: Multiplication Table
# ==========================================

# Project Idea:
# A program that displays the multiplication
# table of a number entered by the user.

# Requirements:
# 1. Ask the user to enter a number.
# 2. Create a counter variable starting at 1.
# 3. Use a while loop.
# 4. Multiply the entered number by the counter.
# 5. Display the multiplication result.
# 6. Repeat until the counter reaches 10.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Ask the user to enter a number.
# 3. Set count to 1.
# 4. While count <= 10:
#       Calculate number * count.
#       Display the multiplication equation.
#       Increase count by 1.
# 5. End the program.

# ==========================================
# Code:
# ==========================================

number = int(input("Enter a number:"))
count = 1

while count <= 10:
    calculate = number * count
    print(f"\t{number} x {count} = {calculate}")
    count = count + 1 #count += 1

# ==========================================
# Testing:
# ==========================================

# Input:
# Enter a number: 5

# Expected Output:
# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# ...
# 5 x 10 = 50
