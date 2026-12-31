
# Simple ATM Simulator

PIN = 1234
balance = 5000

def check_balance():
    print("Your Balance is:", balance)

def deposit():
    global balance
    amount = int(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount
        print("Money deposited successfully!")
    else:
        print("Invalid amount")

def withdraw():
    global balance
    amount = int(input("Enter withdrawal amount: "))

    if amount > 0 and amount <= balance:
        balance = balance - amount
        print("Please collect your money")
    else:
        print("Insufficient balance or invalid amount")

# Login
user_pin = int(input("Enter your PIN: "))

if user_pin == PIN:

    while True:
        print("\nWelcome to ATM")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("Thank you for using ATM")
            break

        else:
            print("Invalid choice")

else:
    print("Wrong PIN!")
