import json
import os

FILE_NAME = "balance.json"


def load_balance():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump({"balance": 0}, file)

    with open(FILE_NAME, "r") as file:
        data = json.load(file)
        return data["balance"]


def save_balance(balance):
    with open(FILE_NAME, "w") as file:
        json.dump({"balance": balance}, file)


def deposit(balance):
    amount = float(input("Enter amount to deposit: "))
    if amount <= 0:
        print("Invalid amount.")
        return balance

    balance += amount
    save_balance(balance)
    print(f"Deposited ₹{amount}")
    return balance


def withdraw(balance):
    amount = float(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Invalid amount.")
    elif amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        save_balance(balance)
        print(f"Withdrawn ₹{amount}")
    return balance


def check_balance(balance):
    print(f"Current Balance: ₹{balance}")


def main():
    balance = load_balance()

    while True:
        print("\n--- Banking System Menu ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            balance = deposit(balance)
        elif choice == "2":
            balance = withdraw(balance)
        elif choice == "3":
            check_balance(balance)
        elif choice == "4":
            print("Thank you for using the Banking System.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
