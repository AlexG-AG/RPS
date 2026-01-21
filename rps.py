import random

def handtype(hand):
    match hand:
            case 0:
                return "Rock"
            case 1:
                return "Paper"
            case 2:
                return "Scissors"

def play():
    play = True
    while play:
        hand_of_god = random.randint(0, 2) # Rock, paper, scissors
        print("Rock, paper, scissors. Decide your fate (Or Q to quit):")
        player_hand = input()

        player_hand = player_hand.lower()

        match player_hand: # Try out this fancy new match/case thing
            case "rock":
                player_choice = 0
            case "paper":
                player_choice = 1
            case "scissors":
                player_choice = 2
            case "q":
                print("Bye bye!")
                play = False
                continue
            case _:
                print("You need to pick something that makes sense.")
                continue

        print(f"You played {handtype(player_choice)} VS. {handtype(hand_of_god)}.")

        if player_choice == hand_of_god:
            print("It's a tie...")

        elif player_choice == 0 and hand_of_god == 2 :
            print("You've Won!")

        elif player_choice == 1 and hand_of_god == 0 :
            print("You've Won!")

        elif player_choice == 2 and hand_of_god == 1 :
            print("You've Won!")

        else:
            print("You've lost...")

def main():
    play()
