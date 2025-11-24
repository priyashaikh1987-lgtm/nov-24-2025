import random
while True:
    user_action = input("enter a choice (rock,paper,scissors): ")
    pa = ["rock","paper","scissors"]
    ca = random.choice(pa)
    print(f"\n you chose {user_action},computer chose {ca}.\n")
    if user_action == ca:
        print("its a tie")
    elif user_action == "rock":
        if ca == "scissors":
            print("you win")
        else:
            print("you lose")
    elif user_action == "scissors":
        if ca == "paper":
            print("you win")
        else:
            print("you lose")
    elif user_action == "paper":
        if ca == "rock":
            print("you win")
        else:
            print("you lose")
    play_again = input("play again? (y/n): ")
    if play_again != "y":
        break