PIN = "1234"


def verify_pin():
    attempts = 3

    while attempts > 0:
        entered = input("Enter your PIN: ")

        if entered == PIN:
            print("Access Granted!")
            return True
        else:
            attempts -= 1
            print(f"Incorrect PIN. Attempts left: {attempts}")

    return False