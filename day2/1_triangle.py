import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create the turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")  # Use turtle shape
my_turtle.color("green")
my_turtle.pensize(3)

# Draw an equilateral triangle (all sides equal)
my_turtle.forward(150)
my_turtle.left(120)
my_turtle.forward(150)
my_turtle.left(120)
my_turtle.forward(150)

# Finish
turtle.done()


"""
import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create the turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")  # Show turtle
my_turtle.color("red")
my_turtle.pensize(3)

# Draw a right-angled triangle
my_turtle.forward(150)     # Base
my_turtle.left(90)
my_turtle.forward(100)     # Height
my_turtle.goto(0, 0)       # Hypotenuse back to origin

# Finish
turtle.done()

"""


"""
import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create the turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.color("purple")
my_turtle.pensize(3)

# Draw a scalene triangle with different side lengths and angles
my_turtle.forward(120)      # Side 1
my_turtle.left(50)          # Angle between side 1 and 2
my_turtle.forward(100)      # Side 2
my_turtle.left(90)          # Angle between side 2 and 3
my_turtle.forward(80)       # Side 3

# Finish
turtle.done()

"""