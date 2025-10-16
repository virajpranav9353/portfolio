import turtle

t = turtle.Turtle()
t.SPEED(1)

#draw house base
t.penup()
t.goto(-100,100)
t.pendown()
t.color("lightgreen")
t.being_fill()

for _ in range(4):
    t.forward(200)
    t.left(90)
    t.end_fill()
    #

#draw roof base

t. color("purple")
t.begin_fill()
t.penup()
t.goto(-100, 100)
t.goto(0,200)

turtle.done