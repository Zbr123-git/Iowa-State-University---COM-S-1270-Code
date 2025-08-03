#Zach Brower    7/2/2025   
#Lab 4
#Writing an interactive story from user input



def main():
    userChoice =  (input('You run into a man and he asks: "Choose 1, 2, or 3" '))
    if userChoice == "1":
        print ("You have choosen incorrectly try again.")
        main()
    if userChoice == "2":
        print("You have choosen incorrectly try again.")
        main()
    if userChoice == "3":
        print("You have choosen correctly, good job.")
    pass


if __name__ == "__main__":
    main()