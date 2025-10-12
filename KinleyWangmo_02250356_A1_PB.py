import random

def guess_number_game():                   # Guess the number game
    """Guess the number game (1–100) with hints and attempt counter."""
    print("\nI'm thinking of a number between 1 and 100...")
    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess the number: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def rock_paper_scissors():                                # Rock-Paper-Scissors game
    """Rock-Paper-Scissors game with randomized computer opponent."""
    print("\nLet's play Rock, Paper, Scissors!")
    choices = ["rock", "paper", "scissors"]
    user_wins = 0
    computer_wins = 0

    while True:
        user_choice = input("Enter rock, paper, or scissors (or 'exit' to quit): ").lower()

        if user_choice == "exit":
            print(f"Final Score → You: {user_wins}, Computer: {computer_wins}")
            break

        if user_choice not in choices:
            print("Invalid choice! Please enter rock, paper, or scissors.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a tie!")
        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "paper" and computer_choice == "rock") or
            (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("You win this round!")
            user_wins += 1
        else:
            print("Computer wins this round!")
            computer_wins += 1


def main():
    """Main menu for Part B (Games)."""
    while True:
        print("\n=== Games Menu ===")
        print("1. Guess Number Game")
        print("2. Rock Paper Scissors Game")
        print("3. Exit program")

        choice = input("Enter your choice (1–3): ")

        if choice == "1":
            guess_number_game()
        elif choice == "2":
            rock_paper_scissors()
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

# Run the program
if __name__ == "__main__":
    main()
