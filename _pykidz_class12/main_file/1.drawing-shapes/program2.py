# import turtle
#
# t = turtle.Turtle()
#
# for _ in range(3):  # Loop 4 times
#     t.forward(100)
#     t.right(120)
#
# turtle.done()


import turtle

# Create screen
screen = turtle.Screen()
screen.bgcolor("skyblue")

# Create turtle
tri = turtle.Turtle()
tri.shape("turtle")
tri.color("darkgreen")
tri.pensize(4)
tri.speed(2)

# Draw an equilateral triangle (3 sides of equal length)
for _ in range(3):
    tri.forward(150)    # Length of side
    tri.left(120)       # Angle between sides

# Finish
turtle.done()
