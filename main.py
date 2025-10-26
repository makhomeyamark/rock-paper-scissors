import random
keep_playing = True

while keep_playing:


    options = ("rock", "paper", "scissors")
    player = None
    computer = random.choice(options)

    player = input("Select a choice (rock, paper, scissors)/(q to quit): ").lower()

    if player == "q":
        keep_playing = False
        break

    if not player in options:
        print("Invalid choice")

    print(f"You:      {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("Tie!")
    elif player == "rock" and computer == "scissors":
        print("You win")
    elif player == "paper" and computer == "rock":
        print("You win")
    elif player == "scissors" and computer == "paper":
        print("You win")
    else:
        print("You lose!")

