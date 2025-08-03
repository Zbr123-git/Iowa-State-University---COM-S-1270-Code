#Zach Brower    7/9/2025
#Lab 5

import tridecagonTurtle


#CITATION: URL - https://runestone.academy/ns/books/published/iowastateuniversity_thinkcspy_summer25/Strings/TurtlesandStringsandLSystems.html
#CITATION: AUTHOR - Miller, Brad / Ranum, David
#CITATION: DATE WRITTEN - 06/21/2025
#CITATION: DATE ACCESSED - 07/09/2025

import turtle
import random

def createLSystem(numIters,axiom):
    startString = axiom
    endString = ""
    for i in range(numIters):
        endString = processString(startString)
        startString = endString

    return endString + 'H'

def processString(oldStr):
    newstr = ""
    for ch in oldStr:
        newstr = newstr + applyRules(ch)

    return newstr

def applyRules(ch):
    newstr = ""
    if ch == 'F':
        newstr = 'F-F++F-F+P'   # Rule 1
    else:
        newstr = ch    # no rules apply so keep the character

    return newstr 

def drawLsystem(aTurtle, instructions, angle, distance):
    for cmd in instructions:
        if cmd == 'F':
            aTurtle.forward(distance)
        elif cmd == 'B':
            aTurtle.backward(distance)
        elif cmd == '+':
            aTurtle.right(angle)
        elif cmd == '-':
            aTurtle.left(angle)
        elif cmd == 'H':
            tridecagonTurtle.drawTridecagon(aTurtle, distance)
        elif cmd == 'P':
            randomX = random.randrange(0, 500)
            randomY = random.randrange(0, 500)
            aTurtle.teleport(randomX, randomY) 

def main():
    inst = createLSystem(4, "F")   # create the string
    print(inst)
    t = turtle.Turtle()            # create the turtle
    wn = turtle.Screen()

    t.up()
    t.back(200)
    t.down()
    t.speed(0)
    drawLsystem(t, inst, 60, 5)   # draw the picture
                                  # angle 60, segment length 5
    wn.exitonclick()

main()
