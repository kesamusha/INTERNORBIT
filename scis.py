import random

# Initialize scores
user_score = 0
computer_score = 0

# Valid choices
choices = ["rock", "paper", "scissors"]

def display_instructions():
    print("\nWelcome to Rock, Paper, Scissors!")
    print("Instructions:")
    print(" - Type 'rock', 'paper', or 'scissors' to play.")
    print(" - Type 'exit' to quit the game.\n")

def get_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

def play_round():
    global user_score, computer_score
    user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

    if user_choice == "exit":
        return False

    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        return True

    computer_choice = random.choice(choices)

    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    winner = get_winner(user_choice, computer_choice)

    if winner == "tie":
        print("It's a tie!")
    elif winner == "user":
        print("You win! 🎉")
        user_score += 1
    else:
        print("Computer wins! 🤖")
        computer_score += 1

    print(f"Score: You {user_score} - {computer_score} Computer\n")
    return True

# Start the game
display_instructions()
while True:
    if not play_round():
        print("\nThanks for playing!")
        print(f"Final Score: You {user_score} - {computer_score} Computer")
        break