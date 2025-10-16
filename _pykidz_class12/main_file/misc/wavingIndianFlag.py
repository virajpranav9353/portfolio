import turtle
import math

# Setup screen
screen = turtle.Screen()
screen.title("🇮🇳 Waving Indian Flag")
screen.bgcolor("skyblue")
pen = turtle.Turtle()
pen.speed(10)
pen.penup()
turtle.colormode(255)

# Constants
start_x = -300
wave_height = 20
stripe_length = 600
stripe_width = 20


# Function to draw a single waving stripe
def draw_wave_stripe(y, color):
    pen.goto(start_x, y)
    pen.color(color)
    pen.begin_fill()

    for x in range(start_x, start_x + stripe_length):
        offset = wave_height * math.sin((x + y) * 0.03)
        pen.goto(x, y + offset)

    for x in reversed(range(start_x, start_x + stripe_length)):
        offset = wave_height * math.sin((x + y + stripe_width) * 0.03)
        pen.goto(x, y + stripe_width + offset)

    pen.goto(start_x, y)
    pen.end_fill()


# Draw saffron, white, green stripes
draw_wave_stripe(100, (255, 153, 51))  # Saffron
draw_wave_stripe(80, (255, 255, 255))  # White
draw_wave_stripe(60, (19, 136, 8))  # Green

# Correct Chakra position: center should be (0, 90), so draw from (0, 90 - radius = 80)
pen.penup()
pen.goto(0, 80)
pen.setheading(0)
pen.pendown()
pen.color("blue")
pen.width(2)
pen.circle(10)

# Draw 24 spokes from center (0, 90)
pen.width(1)
for i in range(24):
    pen.penup()
    pen.goto(0, 90)  # actual center
    pen.setheading(i * 15)
    pen.pendown()
    pen.forward(10)

# Draw flag pole - align left side
pen.penup()
pen.goto(-300, 120)  # a bit above the flag
pen.setheading(-90)
pen.color("black")
pen.width(10)
pen.pendown()
pen.forward(400)  # extend below the flag

pen.hideturtle()
turtle.done()
