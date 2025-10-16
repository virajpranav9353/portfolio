import turtle

# Create a turtle object
kavya = turtle.Turtle()
# Change the shape to a turtle
kavya.shape("turtle")
kavya.pensize(10)

# Set the turtle's color to green
kavya.color("indigo", "green")

# Optional: increase the turtle size
kavya.shapesize(1, 1, 1)
# Move the turtle forward
kavya.forward(100)

# Turn the turtle
kavya.right(90)

# Move forward again
kavya.forward(100)

# Close the window on click
turtle.done()
