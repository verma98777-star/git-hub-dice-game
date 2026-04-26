import random

def roll_dice():
    return random.randint(1, 6)

def play_game():
    while True:
        print("\n1. Roll Dice")
        print("2. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            user_roll = roll_dice()
            computer_roll = roll_dice()

            print("You rolled:", user_roll)
            print("Computer rolled:", computer_roll)

            if user_roll > computer_roll:
                print("You win!")
            elif user_roll < computer_roll:
                print("Computer wins!")
            else:
                print("It's a tie!")

        elif choice == "2":
            print("Game ended")
            break
        else:
            print("Invalid choice")

play_game()