# Menu Programming 
balance = int(input("Enter your initial balance: "))

is_running = True

while is_running:

    print("\n========== ATM MENU ==========")
    print("1. Withdraw Balance")
    print("2. Deposit Balance")
    print("3. Show Balance")
    print("4. Exit")
    print("==============================")

    choice = input("Enter your choice: ")

    if choice == "1":

        amount = int(input("Enter amount to withdraw: "))

        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Withdrawal Successful!")
            print("Available Balance:", balance)

        else:
            print("Insufficient Balance or Invalid Amount!")

    elif choice == "2":

        amount = int(input("Enter amount to deposit: "))

        if amount > 0:
            balance = balance + amount
            print("Deposit Successful!")
            print("Available Balance:", balance)

        else:
            print("Please enter a valid amount!")

    elif choice == "3":

        print("Your Current Balance is:", balance)

    elif choice == "4":

        print("Thank you for using ATM!")
        is_running = False

    else:

        print("Invalid Choice! Please select 1, 2, 3 or 4.")

print("Program Ended.")
