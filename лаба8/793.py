import random

choices = {
    0: "stone",
    1: "scissors",
    2: "paper"
}

while True:
    computer = random.randint(0, 2)

    player = int(input("0-1-2 -> "))

    print("Computer chose", choices[computer])

    if computer == player:
        print("draw")
    elif (player == 0 and computer == 1) or \
         (player == 1 and computer == 2) or \
         (player == 2 and computer == 0):
        print("you won!")
    else:
        print("computer won!")

    cont = input("Continue? (y/n) ")
    if cont != "y":
        print("Thanks for game!")
        break
