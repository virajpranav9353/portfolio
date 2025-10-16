import turtle

screen = turtle.Screen()
screen.title("Cool Emojy 😎")

screen.bgcolor("white")
pen = turtle.Turtle()
pen.speed(3)

# Draw face (yellow circle)
pen.penup()
pen.goto(0, -100)
pen.pendown()
pen.color("yellow")
pen.begin_fill()
pen.circle(100)
pen.end_fill()

# Draw sunglass - left lens (rectangle)
pen.penup()
pen.goto(-60, 40)
pen.setheading(0)
pen.pendown()
pen.color("black")
pen.begin_fill()
for _ in range(2):
    pen.forward(40)
    pen.right(90)
    pen.forward(20)
    pen.right(90)
pen.end_fill()

# Draw sunglass - right lens (rectangle)
pen.penup()
pen.goto(20, 40)
pen.setheading(0)
pen.pendown()
pen.begin_fill()
for _ in range(2):
    pen.forward(40)
    pen.right(90)
    pen.forward(20)
    pen.right(90)
pen.end_fill()

# Connect the bridge of the glasses
pen.penup()
pen.goto(-20, 35)
pen.setheading(0)
pen.pendown()
pen.width(3)
pen.forward(40)

# Draw smiling mouth (arc)
pen.width(5)
pen.penup()
pen.goto(-40, -20)
pen.setheading(-60)
pen.pendown()
pen.circle(50, 120)


# Hide turtle
pen.hideturtle()
turtle.done()
































