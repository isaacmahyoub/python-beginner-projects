# ==========================================
# Project Name: ATM Menu System
# ==========================================

# Project Idea:
# A simple ATM program that allows users
# to withdraw money, deposit money,
# and check their account balance.

# Requirements:
# 1. Store the account balance.
# 2. Store the correct PIN.
# 3. Ask the user to enter their PIN.
# 4. Verify the entered PIN.
# 5. Display the ATM menu.
# 6. Allow the user to withdraw money.
# 7. Allow the user to deposit money.
# 8. Allow the user to check their balance.
# 9. Validate the transaction amount.
# 10. Check the account balance before withdrawal.
# 11. Update the account balance.
# 12. Display appropriate messages.

# ==========================================
# Algorithm:
# ==========================================

# 1. Start the program.
# 2. Set the account balance to 1000.
# 3. Set the correct PIN to "1234".
# 4. Ask the user to enter their PIN.
#
# 5. If the entered PIN is correct:
#       Display the ATM menu.
#       Ask the user to choose an operation.
#
#       If the choice is 1:
#           Ask for the withdrawal amount.
#           If the amount <= 0:
#               Display "Invalid amount!"
#           Else if the amount > account balance:
#               Display "Insufficient balance!"
#           Otherwise:
#               Subtract the amount from the balance.
#               Display "Withdrawal successful!"
#               Display the remaining balance.
#
#       Else if the choice is 2:
#           Ask for the deposit amount.
#           If the amount <= 0:
#               Display "Invalid amount!"
#           Otherwise:
#               Add the amount to the balance.
#               Display "Deposit successful!"
#               Display the remaining balance.
#
#       Else if the choice is 3:
#           Display the current account balance.
#
#       Otherwise:
#           Display "Invalid choice!"
#
# 6. Otherwise:
#       Display "Incorrect PIN!"
#
# 7. End the program.

correct_pin = "1234"
account_balance = 1000

user_pin = input("Enter your PIN: ")

if user_pin == correct_pin:

    print("\n===== ATM MENU =====")
    print("1. Withdraw Money")
    print("2. Deposit Money")
    print("3. Check Balance")

    choice = input("Enter your choice: ")

    if choice == "1":

        withdrawal_amount = float(input("Enter withdrawal amount: "))

        if withdrawal_amount <= 0:
            print("Invalid amount!")

        elif withdrawal_amount > account_balance:
            print("Insufficient balance!")

        else:
            account_balance = account_balance - withdrawal_amount

            print("Withdrawal successful!")
            print(f"Remaining balance: {account_balance:.2f}")

    elif choice == "2":

        deposit_amount = float(input("Enter deposit amount: "))

        if deposit_amount <= 0:
            print("Invalid amount!")

        else:
            account_balance = account_balance + deposit_amount

            print("Deposit successful!")
            print(f"Remaining balance: {account_balance:.2f}")

    elif choice == "3":
        print(f"Current balance: {account_balance:.2f}")

    else:
        print("Invalid choice!")

else:
    print("Incorrect PIN!")
      
