#Zach Brower    7/1/2025    
#Assignment 2
#Creating a calculator

import random

print("Calculator")

print("By: Zach Brower")
print("COMS 127")

print()


def luckyNumber():
    randomNumber = random.randint(0, 101)
    print("Result", randomNumber)

def quit():
    print("Goodbye!")

def exponent():
    exponent1 = int(input("Enter an integer: "))
    exponent2 = int(input("Enter an integer for the exponent: "))
    exponentAnswer = exponent1 ** exponent2
    print("Result", exponentAnswer)


def percentage():
    percentage1 = int(input("Enter an integer: "))
    percentage2 = int(input("Enter an integer: "))
    if percentage2 == 0:
        print("Cannot divide my zero")
        return
    percentageAnswer = percentage1 / percentage2 * 100
    print("Result", percentageAnswer)

def floorDivision():
    floorDivision1 = int(input("Enter an integer: "))
    floorDivision2 = int(input("Enter an integer: "))
    if floorDivision2 == 0:
        print("Cannot divide by zero")
        floorDivision()
        return
    floorDivisionanswer = floorDivision1 // floorDivision2
    print("Result", floorDivisionanswer)

def division():
    division1 = int(input("Enter an integer: "))
    division2 = int(input("Enter an integer: "))
    if division2 == 0:
        print("Cannot divide by zero")
        division()
        return
    divisionAnswer = division1 / division2 
    print("Result", divisionAnswer)

def subtraction():
    subtraction1 = int(input("Enter an integer: "))
    subtraction2 = int(input("Enter an integer: "))
    subtractionAnswer = subtraction1 - subtraction2
    print("Result", subtractionAnswer)

def addition():
    addition1 = int(input("Enter an integer: "))
    addition2 = int(input("Enter an integer: "))
    additionAnswer = addition1 + addition2
    print("Result", additionAnswer)

def calculations():
    mode = input("Please select an option [+], [-], [/], [//], [%], [**]: " )
    print()
    if mode == "+":
        addition() 
    elif mode == "-":
        subtraction()
    elif mode == "/":
        division()
    elif mode == "//":
        floorDivision()
    elif mode == "%":
        percentage()
    elif mode == "**":
        exponent()
    elif mode not in "+" "-" "/" "//" "%" "**":
        print("ERROR: Please select a valid option")
        calculations()

def main():
    print("What would you like to do?")
    print()
    userChoice = (input("[c]alculator, [l]ucky number, [q]uit: "))
    print()
    if userChoice == "c":
        calculations()
    elif userChoice == "l":
        luckyNumber()
    elif userChoice == "q":
        quit()
    elif userChoice not in "c" "l" "q":
        print("ERROR: Please select a valid option")
        main()
 


if __name__ == "__main__":
    main()