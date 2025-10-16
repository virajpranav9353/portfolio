import turtle
import math
import time

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Spinning Ashoka Chakra 🇮🇳")

# Chakra setup
chakra = turtle.Turtle()
chakra.speed(0)
chakra.hideturtle()
chakra.color("blue")
chakra.width(2)
turtle.colormode(255)

# Constants
center_x = 0
center_y = 0
radius = 50
num_spokes = 24


# Function to draw the Ashoka Chakra at a given angle
def draw_chakra(angle_offset):
    chakra.clear()

    # Draw outer circle
    chakra.penup()
    chakra.goto(center_x, center_y - radius)
    chakra.setheading(0)
    chakra.pendown()
    chakra.circle(radius)

    # Draw spokes with rotation
    for i in range(num_spokes):
        angle = angle_offset + (360 / num_spokes) * i
        chakra.penup()
        chakra.goto(center_x, center_y)
        chakra.setheading(angle)
        chakra.pendown()
        chakra.forward(radius)


# Animation loop
angle_offset = 0
while True:
    draw_chakra(angle_offset)
    angle_offset += 5
    time.sleep(0.05)
