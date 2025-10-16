import turtle
import colorsys

# Setup
screen = turtle.Screen()
screen.bgcolor("black")
pen = turtle.Turtle()
pen.speed(0)
turtle.colormode(255)

# Colors using HSV (for smooth rainbow transitions)
hue = 0
n = 36  # number of layers

for i in range(n):
    pen.penup()
    pen.goto(0, 0)
    pen.pendown()

    # Get a smooth color
    r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
    pen.color(int(r * 255), int(g * 255), int(b * 255))

    # Mandala pattern: draw a circle and turn a bit
    pen.circle(100)
    pen.right(360 / n)
    hue += 0.02  # change color slightly each step

pen.hideturtle()
turtle.done()
