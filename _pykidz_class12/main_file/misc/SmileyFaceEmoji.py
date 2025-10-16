import turtle

screen = turtle.Screen()
screen.title("Smiley Emoji")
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

# Draw left eye
pen.penup()
pen.goto(-35, 40)
pen.setheading(0)
pen.pendown()
pen.color("black")
pen.begin_fill()
pen.circle(10)
pen.end_fill()

# Draw right eye
pen.penup()
pen.goto(35, 40)
pen.setheading(0)
pen.pendown()
pen.begin_fill()
pen.circle(10)
pen.end_fill()

# Draw smiling mouth (arc)
pen.width(5)
pen.penup()
pen.goto(-40, -20)
pen.setheading(-60)
pen.pendown()
pen.circle(50, 120)

pen.hideturtle()
turtle.done()
