import random
play = True
num = str(random.randint(10,20))
print("i will generate a number form 10 to 20")
while play:
    guess = input("give me your best guess: \n")
    print(num)
    if num == guess:
        print("you win the game")
        break
    else:
        print("your guess is wrong try again")