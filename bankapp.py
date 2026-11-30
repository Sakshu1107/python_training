
balance = 100000

def deposit(balance):
    amount = int(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount
        print("Amount deposited successfully.")
    else:
        print("Enter positive amount.")

    return balance


def withdraw(balance):
    amount = int(input("Enter withdraw amount: "))

    if amount > balance:
        print("Insufficient balance.")
    elif amount <= 0:
        print("Enter positive amount.")
    else:
        balance = balance - amount
        print("Withdraw successful.")

    return balance


while True:
    try:
        option = int(input(
            "\nSelect the process you want to do:"
            "\n1. Deposit"
            "\n2. Withdraw"
            "\n3. Balance"
            "\n4. Quit"
            "\nEnter option: "
        ))

        if option == 1:
            balance = deposit(balance)

        elif option == 2:
            balance = withdraw(balance)

        elif option == 3:
            print("Remaining balance is:", balance)

        elif option == 4:
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid option.")

    except ValueError:
        print("Invalid input. Please enter a number.")
