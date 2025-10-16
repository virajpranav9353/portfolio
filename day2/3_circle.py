'''
import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.color("red")
my_turtle.pensize(2)
my_turtle.speed(0)

# Draw a circle using loop
for _ in range(360):        # 360 tiny steps
    my_turtle.forward(1)    # move 1 unit
    my_turtle.left(1)       # turn 1 degree

# Finish
turtle.done()
'''
'''
import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.color("blue")
my_turtle.pensize(3)

# Draw a circle (radius = 100)
my_turtle.circle(100)

# Finish
turtle.done()
'''
'''
import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.pensize(2)
my_turtle.color("blue")
my_turtle.speed(3)

# === Change this value to draw different polygons ===
sides =  6 # Example: 3=Triangle, 4=Square, 5=Pentagon, etc.

# Calculate angle between sides
angle = 360 / sides

# Draw the polygon
for _ in range(sides):
    my_turtle.forward(100)
    my_turtle.left(angle)

# Finish
turtle.done()

'''


'''
#multiple polygons
import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("lightyellow")

# Create turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.pensize(2)
my_turtle.speed(5)

# List of (number of sides, color)
polygons = [
    (3, "red"),       # Triangle
    (4, "blue"),      # Square
    (5, "green"),     # Pentagon
    (6, "orange"),    # Hexagon
    (8, "purple"),    # Octagon
]

# Starting position
start_x = -200

for sides, color in polygons:
    my_turtle.penup()
    my_turtle.goto(start_x, 0)
    my_turtle.pendown()
    my_turtle.color(color)

    angle = 360 / sides
    for _ in range(sides):
        my_turtle.forward(60)
        my_turtle.left(angle)

    start_x += 150  # move to the right for next polygon

# Finish
turtle.done()
'''