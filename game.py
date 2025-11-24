import random
from enum import Enum
class Action(Enum):
    Rock ='rock'
    Paper ='paper'
    Scissors ='scissors'
def determine_winner(user_action,computer_action):
    if user_action ==computer_action:
        print(f"Both players selected {user_action.name}. It's a tie!")
    elif user_action==Action.Rock:
        if computer_action == Action.Scissors:
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif user_action==Action.Paper:
        if computer_action==Action.Rock:
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif user_action==Action.Scissors:
        if computer_action==Action.Paper:
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")
def play_game(user_action):
    choices=[Action.Rock, Action.Paper, Action.Scissors]
    computer_action=random.choice(choices)

    print("User chose: {user_action.name}")
    print("Computer chose: {computer_action.name}")
    determine_winner(user_action,computer_action)
play_game