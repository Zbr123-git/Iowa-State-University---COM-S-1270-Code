#Zach Brower    7/2/2025
#Lab 4
#Importing old functions to be used in overarcing calculation

import myShapes
import myPhysics
import myOhmsLaw
import myFinances

def main():
    running = True
    while running:
        choice = input("Which operation would you like to use? [s]hapes, [p]hysics, [o]hms law, [f]inances, [q]uit ")

        if choice == "s":
            shapesChoice = input("Please select an operation: Area of [r]ectangle, [p]erimeter of rectangle, [a]rea of circle, [c]ircumference of circle ")
            if shapesChoice == "r":
                myShapes.areaOfRectangle()
            if shapesChoice == "p":
                myShapes.perimeterOfRectangle()
            if shapesChoice == "a":
                myShapes.areaOfCircle()
            if shapesChoice == "c":
                myShapes.circumferenceOfCircle()

        elif choice == "p":
            physicsChoice = input("Please select an operation: [d]istance, [velocity] ")
            if physicsChoice == "d":
                myPhysics.findDistance()
            if physicsChoice == "v":
                myPhysics.findVelocity()

        elif choice == "o":
            ohmsLawChoice = input("Please select an operation: [v]oltage, [resistance], [current] ")
            if ohmsLawChoice == "v":
                myOhmsLaw.findVoltage()
            if ohmsLawChoice == "r":
                myOhmsLaw.findResistance()
            if ohmsLawChoice == "c":
                myOhmsLaw.findCurrent()

        elif choice == "f":
            financesChoice = input("Please select an operation: [a]pr, [c]ompound interest")
            if financesChoice == "a":
                myFinances.findApr()
            if financesChoice == "c":
                myFinances.findCompound()
        
        elif choice == "q":
            running = False
        else:
            print("Please select a valid option")
            


if __name__ == "__main__":
    main()