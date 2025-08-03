#Zach Brower    7/2/2025
#Lab 4
#Drawing multiple Tridecagons with previously created turtle function


import turtle

def drawTridecagon(t, s):
    for i in range(13):
        t.forward(s)
        t.left(27.69)

    
    
    
def drawMultipleTridecagons(s, x, y, nr, sr, t):
    for i in range (nr):
        t.penup()
        t.goto(x + i * sr, y)
        t.pendown()
        drawTridecagon(t, s)

    



def main():
    s = int(input("input length of size as interger: "))
    x = int(input("input x starting point as integer: "))
    y = int(input("input y starting point as integer: "))
    nr = int(input("Input number of repititions as an integer : "))
    sr = int(input("input an integer for space between each "))

    t = turtle.Turtle()
    t.pencolor("white")

    
    t.penup()
    t.goto(x, y)
    t.pendown()
    
   
    wn = turtle.Screen()
    wn.bgcolor("teal")

    

    drawMultipleTridecagons(s, x, y, nr, sr, t)

    wn.exitonclick()
    


if __name__ == "__main__":
    main()