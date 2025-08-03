#Zach Brower
#Lab 9
#Creating a rock paper scissors game against the CPU


import random








def determineWinner(player, computer):
    if player == 2:
        return "Player wins"
    elif computer == 2:
        return "Computer wins"
    #else:
        #print("Draw")



def generateComputerMove(int):
    if int == 1:
        print("Computer chooses rock")
        return 1
    elif int == 2:
        print("Computer chooses paper")
        return 2
    elif int == 3:
        print("Computer chooses scissors")
        return 3


def getPlayerMove():
    playerMove = input("Rock, paper, or scissors? ").lower()
    if playerMove == "rock":
        return 1
    elif playerMove == "paper":
        return 2
    elif playerMove == "scissors":
        return 3


def playRound(player, computer):
    if player == 1:
        if computer == 1:
            print("Draw")
            return "Draw"
        elif computer == 2:
            print("Computer win")
            return "Computer win"
        elif computer == 3:
            print("Player win")
            return "Player win"
    elif player == 2:
        if computer == 1:
            print("Player win")
            return "Player win"
        elif computer == 2:
            print("Draw")
            return "Draw"
        elif computer == 3:
            print("Computer win")
            return "Computer win"
    elif player == 3:
        if computer == 1:
            print("Computer win")
            return "Computer win"
        elif computer == 2:
            print("Player win")
            return "Player win"
        elif computer == 3:
            print("Draw")
            return "Draw"



def main():
    computerWins = 0
    playerWins = 0
    totalRounds = 3
    rounds = 0
    while rounds < totalRounds and playerWins < 2 and computerWins < 2:
        playerMove = getPlayerMove()
        computerMove = generateComputerMove(random.randint(1, 3))
        round = playRound(playerMove, computerMove)
        if round == "Player win":
            playerWins += 1
        elif round == "Computer win":
            computerWins += 1
        rounds += 1

    winner = determineWinner(playerWins, computerWins)
    print(winner)


if __name__ == "__main__":
    main()