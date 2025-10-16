import turtle

#screen setup
screen = turtle.Screen()
screen.title("Indian National Flag")
screen.bgcolor("black")

#create turtle
pen = turtle.Turtle()
pen.speed(10)


# Function to draw a rectangle
def draw_rectangle(color, x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.color(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(300)
        pen.right(90)
        pen.forward(60)
        pen.right(90)
    pen.end_fill()

# draw the three stripes
draw_rectangle("orange",-150, 100)
draw_rectangle("white",-150, 40)
draw_rectangle("green",-150, -20)

# Correct Chakra circle placement
# White band center is at y = 10; to draw centre go to y=10 - radius = -10
pen.penup()
pen.goto(0, -10)
pen.setheading(0)
pen.pendown()
pen.color("blue")
pen.width(2)
pen.circle(20)

# Draw 24 spokes from actual center (0,10)
pen.width(1)
for i in range(24):
    pen.penup()
    pen.goto(0, 10)
    pen.setheading(i * 20)
    pen.pendown()
    pen.forward(20)

# Hide turtle
pen.hideturtle()

#keep the window open
turtle.done()












