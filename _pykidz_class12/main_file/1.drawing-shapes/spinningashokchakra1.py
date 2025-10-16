import turtle
import math
import time

# Set up screen
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("spinning ashoka chakra ")

#chakra setup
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


#function to draw the ashoka chakra at a given angle 1 usage
def draw_chakra(angle_offset):
    chakra.clear()

    # draw outer circle
    chakra.penup()
    chakra.goto(center_x, center_y - radius)
    chakra.setheading(0)
    chakra.pendown()
    chakra.circle(radius)

    #draw spokes with rotation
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





