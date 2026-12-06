# Day 30 - Easy ATM System (saves balance in a TXT file)

PIN = "1234"
FILE = "balance.txt"


def read_balance():
    try:
        with open(FILE, "r") as f:
            return float(f.read())
    except FileNotFoundError:
        return 1000.0          # starting balance for a new user


def save_balance(balance):
    with open(FILE, "w") as f:
        f.write(str(balance))


# ---- login ----
for attempt in range(3):
    if input("Enter PIN: ") == PIN:
        break
    print("Wrong PIN!")
else:
    print("Card blocked.")
    exit()

# ---- menu ----
balance = read_balance()

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = float(input("Deposit amount: "))
        balance = balance + amount
        save_balance(balance)
        print("Deposited! New balance:", balance)

    elif choice == "3":
        amount = float(input("Withdraw amount: "))
        if amount > balance:
            print("Not enough money!")
        else:
            balance = balance - amount
            save_balance(balance)
            print("Please take your cash. New balance:", balance)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice")