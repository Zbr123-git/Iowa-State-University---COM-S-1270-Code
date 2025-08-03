#Zach Brower    7/8/2025
#Assignment 3
#Creating a game called Nimgrab 


import random


#Header
print("NIMGRAB!")
print()
print("By: Zach Brower")
print("[COMS 1270]")
print()

# Game with computer
def computerGame():
    itemsLeft = random.randrange(20, 26)
    print(itemsLeft)
    print("*" * itemsLeft)
    while True:
        if itemsLeft >= 3:
            choice = int(input("How many items would you like to take? Input integer [1 - 3] "))
            if choice not in [1, 2, 3]:
                print("Please only choose 1, 2, or 3 items. ")
            else:
                itemsLeft -= choice
                print(itemsLeft)
                if itemsLeft == 0:
                        print("You lose")
                        main()
                print("*" * itemsLeft)
                if itemsLeft >= 4:
                    computerChoice = random.randrange(1, 4)
                    itemsLeft -= computerChoice
                    print(f"The computer takes:", computerChoice, "items.")
                    print(itemsLeft)
                    print("*" * itemsLeft)
                elif itemsLeft == 3:
                    computerChoice = random.randrange(1, 3)
                    itemsLeft -= computerChoice
                    print(f"The computer takes:", computerChoice, "items.")
                    print(itemsLeft)
                    print("*" * itemsLeft)
                elif itemsLeft == 2: 
                    computerChoice = 1
                    itemsLeft -= 1
                    print(f"The computer takes:", computerChoice, "item.")
                    print(itemsLeft)
                    print("*" * itemsLeft)
                    choice = int(input("How many items would you like to take? Input integer [1] "))
                    if choice not in [1]:
                        print("Please only choose 1 item. ")
                    else:
                        itemsLeft -= choice
                        print(itemsLeft)
                        print("*" * itemsLeft)
                    if itemsLeft == 0:
                        print("You lose")
                        main()
                elif itemsLeft == 1:
                    computerChoice = 1
                    print(f"The computer takes:", computerChoice, "item.")
                    itemsLeft = 0
                    print(itemsLeft)
                    print("You win!")
                    main()
        elif itemsLeft == 2:
            while True:
                choice = int(input("How many items would you like to take? Input integer [1 - 2] "))
                if choice not in [1, 2]:
                    print("Please only choose 1 or 2 items. ")
                else:
                    itemsLeft -= choice
                    print(itemsLeft)
                    if itemsLeft == 0:
                        print("You lose")
                        main()
                    print("*" * itemsLeft)
                    if itemsLeft == 1:
                        computerChoice = 1
                        print(f"The computer takes:", computerChoice, "item.")
                        itemsLeft = 0
                        print(itemsLeft)
                        print("You win!")  
                        main()
        elif itemsLeft == 1:
            choice = int(input("How many items would you like to take? Input integer [1] "))
            if choice not in [1]:
                print("Please only choose 1 item. ")
            else:
                itemsLeft -= choice
                print(itemsLeft)
            if itemsLeft == 0:
                print("You lose")
                main()
        elif itemsLeft == 0:
            main()


# Game with another player
def playerGame():
    itemsLeft = random.randrange(20, 26)
    print(itemsLeft)
    print("*" * itemsLeft)
    playerCount = 0
    while True:
        if itemsLeft >= 3:
            choice = int(input("How many items would you like to take? Input integer [1 - 3] "))
            if choice not in [1, 2, 3]:
                print("Please only choose 1, 2, or 3 items. ")
            else:
                itemsLeft -= choice
                print(itemsLeft)
                print("*" * itemsLeft)
                playerCount += 1
        elif itemsLeft == 2:
            choice = int(input("How many items would you like to take? Input integer [1 - 2] "))
            if choice not in [1, 2]:
                print("Please only choose 1 or 2 items. ")
            else:
                itemsLeft -= choice
                print(itemsLeft)
                print("*" * itemsLeft)
                playerCount += 1
        elif itemsLeft == 1:
            choice = int(input("How many items would you like to take? Input integer [1] "))
            if choice not in [1]:
                print("Please only choose 1 item. ")
            else:
                itemsLeft -= choice
                print(itemsLeft)
                print("*" * itemsLeft)
                playerCount += 1
        if itemsLeft == 0:
            if playerCount % 2:
                print("Player 2 has won!")
            else: 
                print("Player 1 has won!")
            main()


# Menu
def main():
    menu = input("Select an option: [p]lay, [r]ules, [q]uit: ")
    
    #Quit
    if menu == "q": 
        print()
        print("Thank you for playing!") 
        quit()

    #Rules
    elif menu == "r": 
        print()
        print("Players will take turns taking items from the row of randomly presented items. To win the game you must not be the player to take the last item. You may not take more items than are presented.") 
        print()
        main()
        
    #Players
    elif menu == "p": 
        while True:
            players = input("Would you play to play against another [p]layer or the [c]omputer? ")
            if players == "p":
                playerGame()
                break
            elif players == "c":
                computerGame()
                break
            else: 
                print("Please select a valid option")     
    
    #Error
    else: 
        print("Please select a valid option")
        main()
   
        


if __name__ == "__main__":
    main()