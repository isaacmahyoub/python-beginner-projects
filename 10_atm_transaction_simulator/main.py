# ==========================================
# Project Name: ATM Transaction Simulator
# ==========================================

# Project Idea:
# A simple ATM program that allows users
# to perform multiple transactions until
# they choose to exit.

# Requirements:
# 1. Set the account balance to 1000.
# 2. Display the ATM menu.
# 3. Allow the user to choose an operation.
# 4. Option 1: Withdraw money.
# 5. Option 2: Deposit money.
# 6. Option 3: Check balance.
# 7. Option 4: Exit the program.
# 8. Validate withdrawal and deposit amounts.
# 9. Use a while loop to repeat the menu.
# 10. Display appropriate messages.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set account_balance to 1000.
# 3. Set choice to 0.
# 4. While choice != 4:
#       Display the ATM menu.
#       Ask the user to choose an operation.
#
#       If choice == 1:
#           Ask for withdrawal amount.
#           If amount <= 0:
#               Display "Invalid amount!"
#           Else if amount > account_balance:
#               Display "Insufficient balance!"
#           Otherwise:
#               Subtract amount from balance.
#               Display "Withdrawal successful!"
#               Display the remaining balance.
#
#       Else if choice == 2:
#           Ask for deposit amount.
#           If amount <= 0:
#               Display "Invalid amount!"
#           Otherwise:
#               Add amount to balance.
#               Display "Deposit successful!"
#               Display the remaining balance.
#
#       Else if choice == 3:
#           Display current balance.
#
#       Else if choice == 4:
#           Display "Thank you for using our ATM!"
#
#       Otherwise:
#           Display "Invalid choice!"
#
# 5. End the program.

# ==========================================
# Code:
# ==========================================

account_balance = 1000
choice = 0

while choice != 4:

    print("\n========== ATM MENU ==========")
    print("1. Withdraw Money")
    print("2. Deposit Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        withdrawal_amount = float(input("Enter withdrawal amount: "))

        if withdrawal_amount <= 0:
            print("Invalid amount!")

        elif withdrawal_amount > account_balance:
            print("Insufficient balance!")

        else:
            account_balance = account_balance - withdrawal_amount

            print("Withdrawal successful!")
            print(f"Remaining balance: {account_balance:.2f}")

    elif choice == 2:

        deposit_amount = float(input("Enter deposit amount: "))

        if deposit_amount <= 0:
            print("Invalid amount!")

        else:
            account_balance = account_balance + deposit_amount

            print("Deposit successful!")
            print(f"Remaining balance: {account_balance:.2f}")

    elif choice == 3:

        print(f"Current balance: {account_balance:.2f}")

    elif choice == 4:

        print("Thank you for using our ATM!")

    else:
        print("Invalid choice!")

# ==========================================
# Testing:
# ==========================================

# Initial Balance: 1000

# Operation 1:
# Withdraw 200
# Expected Balance: 800

# Operation 2:
# Deposit 500
# Expected Balance: 1300

# Operation 3:
# Check Balance
# Expected Output: 1300

# Operation 4:
# Exit
# Expected Output:
# Thank you for using our ATM!
