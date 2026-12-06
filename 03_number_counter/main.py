# ==========================================
# Project Name: Number Counter
# ==========================================

# Project Idea:
# Count from 1 to the number entered by the user.

# Requirements:
# 1. Ask the user to enter a number.
# 2. Use a while loop.
# 3. Display numbers from 1 to the given number.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Get a number from the user.
# 3. Set count = 1.
# 4. While count <= number:
#       Display count.
#       Increase count by 1.
# 5. End the program.

# ==========================================
# Code:
# ==========================================

number = int(input("Enter a number: "))

count = 1

while count <= number:
    print(count)
    count += 1

# ==========================================
# Testing:
# ==========================================

# Example:
# Enter a number: 5

# Expected Output:
# 1
# 2
# 3
# 4
# 5
