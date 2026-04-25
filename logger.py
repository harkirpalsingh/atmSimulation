from datetime import datetime
import os

FILE_PATH = "data/statement.txt"


def log_transaction(transaction_type, amount):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{now}: {transaction_type} - ₹{amount}\n"

    # Ensure folder exists
    os.makedirs("data", exist_ok=True)

    with open(FILE_PATH, "a") as file:
        file.write(entry)


def show_statement():
    try:
        with open(FILE_PATH, "r") as file:
            print("\n===== STATEMENT =====")
            print(file.read())

    except FileNotFoundError:
        print("No transactions found yet.")