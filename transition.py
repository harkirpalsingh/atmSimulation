from logger import log_transaction

balance = 1000.0


def check_balance():
    print(f"Current Balance: ₹{balance:.2f}")


def deposit():
    global balance

    try:
        amount = float(input("Enter amount to deposit: "))

        if amount <= 0:
            print("Amount must be positive.")
            return

        balance += amount
        log_transaction("Deposit", amount)

        print(f"₹{amount} deposited successfully.")

    except ValueError:
        print("Invalid input! Please enter a numeric value.")


def withdraw():
    global balance

    try:
        amount = float(input("Enter amount to withdraw: "))

        if amount <= 0:
            print("Amount must be positive.")
            return

        if amount > balance:
            print("Insufficient balance!")
            return

        balance -= amount
        log_transaction("Withdrawal", amount)

        print(f"₹{amount} withdrawn successfully.")

    except ValueError:
        print("Invalid input! Please enter a numeric value.")