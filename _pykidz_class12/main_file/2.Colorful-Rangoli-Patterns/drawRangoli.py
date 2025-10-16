import turtle

# Setup the screen
screen = turtle.Screen()
screen.bgcolor("black")

# Setup the turtle
t = turtle.Turtle()
t.speed(0)  # Fast drawing
t.width(2)

# List of colors for the Rangoli pattern
colors = ["red", "yellow", "blue", "green", "purple", "orange"]

# Draw the Rangoli pattern
for i in range(36):  # Number of circles
    t.color(colors[i % len(colors)])  # Change color
    t.circle(100)  # Draw a circle
    t.left(10)  # Turn the turtle slightly

# Hide the turtle and show the pattern
t.hideturtle()

# Keep the window open until clicked
turtle.done()
