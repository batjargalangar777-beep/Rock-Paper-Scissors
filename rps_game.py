import random

choices = ["rock", "paper", "scissors"]

# Score variables
player_score = 0
computer_score = 0
ties = 0

while True:
    player = input("Enter rock, paper, scissors (or 'quit' to stop): ").lower()

    if player == "quit":
        print("\nFinal Score:")
        print("You:", player_score, " | Computer:", computer_score, " | Ties:", ties)
        print("Thanks for playing! 👋")
        break

    if player not in choices:
        print("Invalid choice! Please try again.")
        continue

    computer = random.choice(choices)

    print("\nYou chose:", player)
    print("Computer chose:", computer)

    if player == computer:
        print("It's a tie!")
        ties += 1
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print("Current Score → You:", player_score, "| Computer:", computer_score, "| Ties:", ties)
    print("-" * 40)
