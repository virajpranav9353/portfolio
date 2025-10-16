import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")

# Create the turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")  # Show turtle shape
my_turtle.color("blue")
my_turtle.pensize(3)

# Draw a rectangle (width = 200, height = 100)
my_turtle.forward(200)   # Move forward by 200 units
my_turtle.left(90)       # Turn left by 90 degrees
my_turtle.forward(100)
my_turtle.left(90)
my_turtle.forward(200)
my_turtle.left(90)
my_turtle.forward(100)

my_turtle.hideturtle()

# Finish
turtle.done()
