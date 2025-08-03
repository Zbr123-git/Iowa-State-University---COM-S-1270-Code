#Zach Brower    6/29/2025
#Lab 3
#Drawing a Tridecagon with turtle

#CITATION - URL: https://testbook.com/maths/tridecagon
#CITATION - Date Accessed: 6/29/2025

import turtle

def drawTridecagon(t, s):
    for i in range(13):
        t.forward(s)
        t.left(27.69)

def main():
    s = int(input("input length of size as interger: "))
    x = int(input("input x starting point as integer: "))
    y = int(input("input y starting point as integer: "))

    wn = turtle.Screen()
    wn.bgcolor("teal")

    t = turtle.Turtle()
    t.pencolor("white")
    
    t.penup()
    t.goto(x, y)
    t.pendown()

    drawTridecagon(t, s)

    wn.exitonclick()

if __name__ == "__main__":
    main()