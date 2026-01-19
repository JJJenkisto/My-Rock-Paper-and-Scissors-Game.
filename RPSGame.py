import time
import random
import os

def clear_console():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def playRPS(playerChoice, botChoice):
    #If draw.
    if playerChoice == botChoice:
        print("Draw. Lame.")
        return "draw"
    #If win
    elif playerChoice == "Rock" and botChoice == "Scissors":
        print("You win! Awesome!")
        return "player"
    elif playerChoice == "Paper" and botChoice == "Rock":
        print("You win! Awesome!")
        return "player"
    elif playerChoice == "Scissors" and botChoice == "Paper":
        print("You win! Awesome!")
        return "player"
    #If you suck
    else:
        print("You suck!")
        return "bot"

# Start the game
while True:
    print("You have initiated the Rock, Paper, Scissors duel where you will be fighting for your job!")
    # Score
    botScore = 0
    playerScore = 0
    # pick one from these
    choices = ["Rock", "Paper", "Scissors"]

    while playerScore < 3 and botScore < 3:
        print("The first one who gets 3 points will get the job!")
        print("-" * 20)
    #Check if the input is viable
        playerChoice  = ""
        while playerChoice not in choices:
            playerChoice = input("Rock, Paper or Scissors?: ").strip().title()
            if playerChoice not in choices:
                print("Invalid choice.")

    # Bot picks
        botChoice = random.choice(choices)

    # Print results
        print(f"You picked: {playerChoice}")
        print(f"Bot picked: {botChoice}")

    #Call the function to check the result and update the score
        result = playRPS(playerChoice, botChoice)

    #Win conditions
        if (result == "player"):
            playerScore += 1
        elif(result == "bot"):
            botScore += 1
        time.sleep(2)

        clear_console()
        print(f"The score is -> Player {playerScore} | Bot {botScore}")
        """ time.sleep(1) """

    #Winner Announcement

    if playerScore == 3:
        print("You beat the bot!")
    else:
        print("You really suck! Now AI will take over your job! And soon your world!")

    #replay
    replay = input("Do you want to play again? (y/n): ").lower()
    if replay != "y":
        print("Thank you for playing!")
        break
