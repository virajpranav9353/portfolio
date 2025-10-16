import turtle

t = turtle.Turtle()
t.speed(3)

 # Draw house base
t.penup()
t.goto(-100, -100)
t.pendown()
t.color("lightgreen")
t.begin_fill()
for _ in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()

# Draw roof base
t.color("purple")
t.begin_fill()
t.penup()
t.goto(-100, 100)
t.goto(0, 200)
t.goto(100, 100)
t.goto(-100, 100)
t.end_fill()

# Draw door
t.penup()
t.goto(-30, -100)
t.pendown()
t.color("brown")
t.begin_fill()
for _ in range(2):
    t.forward(60)
    t.left(90)
    t.forward(100)
    t.left(90)
t.end_fill()

t.hideturtle()
turtle.done()
