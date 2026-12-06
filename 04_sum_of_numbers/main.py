# ==========================================
# Project Name: Sum of Numbers
# ==========================================

# Project Idea:
# A simple program that calculates
# the sum of numbers from 1 to 10.

# Requirements:
# 1. Create a counter variable.
# 2. Create a total variable.
# 3. Use a while loop.
# 4. Add numbers from 1 to 10.
# 5. Display the final sum.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set count to 1.
# 3. Set total to 0.
# 4. While count <= 10:
#       Add count to total.
#       Increase count by 1.
# 5. Display the total.
# 6. End the program.

# ==========================================
# Code:
# ==========================================

count = 1
total = 0

while count <= 10:
    total = total + count
    count += 1

print(f"Sum = {total}")

# ==========================================
# Testing:
# ==========================================

# Expected Output:
# Sum = 55
