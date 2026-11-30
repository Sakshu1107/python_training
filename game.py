
import random

while True:

    user = input("Enter rock, paper or scissors: ")

    computer = random.choice(["rock", "paper", "scissors"])

    print("Computer chose:", computer)

    if user == computer:
        print("Match Draw!")

    else:
        if user == "rock":
            if computer == "scissors":
                print("You Win!")
            else:
                print("Computer Wins!")

        else:
            if user == "paper":
                if computer == "rock":
                    print("You Win!")
                else:
                    print("Computer Wins!")

            else:
                if computer == "paper":
                    print("You Win!")
                else:
                    print("Computer Wins!")

    choice = input("Do you want to play again? yes/no: ")

    if choice == "no":
        print("Thank You!")
        break
