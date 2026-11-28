from random import choice
game_choices = ["Rock", "Paper", "Scissors"]
consent = input("Wanna play game? (Yes or No. And don't space):").capitalize()

if consent == 'Yes':
    while consent == 'Yes' or 'Sure' or 'Yeah':
        print("Okay. Lets play")
        players_choice = input("Rock, Paper, or Scissoror").capitalize()
        computers_choice = choice(game_choices)
        result = None

        while players_choice not in game_choices:
            players_choice = input("Pick a move").capitalize()
        if players_choice == computers_choice:
            print("Computer's choice: {computers_choice}")
            print("Player's choice: {players_choice}")
            print("Its a tie")
        else:
            if players_choice == "Rock":
                if computers_choice == "Paper":
                    result = "You lose ):"
                elif computers_choice == "Scissors":
                    result = "You win!"
            if players_choice == "Paper":
                if computers_choice == "Scissors":
                    result = "You lose ):"
                elif computers_choice == "Rock":
                    result = "You win!"
            if players_choice == "Scissors":
                if computers_choice == "Rock":
                    result = "You lose ):"
                elif computers_choice == "Paper":
                    result = "You win!"
            print("Computer's choice: {computers_choice}")
            print("Player's choice: {players_choice}")
            print()
            print(result)

        print()
        second_concent = input("Wanna play again?:").capitalize()

        if second_concent != 'Yes' or 'Sure' or 'Yeah':
            print("Ait. Bye")
            break
else:
    print('Okay, fine suit yourself')