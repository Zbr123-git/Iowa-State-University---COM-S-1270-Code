#Zach Brower    6/25/2025
#Lab 2
#Write intials using Turtle

import turtle
wn = turtle.Screen()
wn.bgcolor("teal")

initials = turtle.Turtle()
initials.color = ("black")
initials.pensize(10)


#remove at end
#initials.speed('fastest')

initials.fillcolor("yellow")
initials.begin_fill()

initials.penup()
initials.right(180)
initials.forward(500)
initials.right(90)
initials.forward(250)
initials.pendown()
initials.right(90)
initials.forward(200)
initials.right(135)
initials.forward(275)
initials.left(135)
initials.forward(200)

initials.end_fill()

initials.fillcolor("red")
initials.begin_fill()

initials.penup()
initials.forward(125)
initials.pendown()
initials.pencolor("white")
initials.fillcolor = ("red")
initials.begin_fill
initials.left(90)
initials.forward(200)
initials.right(90)
initials.forward(150)
initials.right(90)
initials.forward(100)
initials.right(90)
initials.forward(150)
initials.right(180)
initials.forward(150)
initials.right(90)
initials.forward(100)
initials.right(90)
initials.forward(150)

initials.end_fill()

wn.exitonclick()