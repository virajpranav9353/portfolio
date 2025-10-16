import turtle

# Screen setup
screen = turtle.Screen()
screen.title("Indian National Flag")
screen.bgcolor("white")


# Create turtle
pen = turtle.Turtle()
pen.speed(200)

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

# Draw the three stripes
draw_rectangle("orange", -150, 100)   # Saffron
draw_rectangle("white", -150, 40)     # White
draw_rectangle("green", -150, -20)    # Green

# Correct Chakra circle placement
# White band center is at y = 10; to draw circle centered there, go to y = 10 - radius = -10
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
    pen.goto(0, 10)  # Actual center of Ashoka Chakra
    pen.setheading(i * 15)
    pen.pendown()
    pen.forward(20)

# Hide turtle
pen.hideturtle()

# Keep the window open
turtle.done()
