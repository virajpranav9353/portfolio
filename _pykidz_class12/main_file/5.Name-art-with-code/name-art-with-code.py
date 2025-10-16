import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")

# Set up turtle
t = turtle.Turtle()
t.color("white")
t.pensize(4)
t.speed(1)

# Write your name (up to 20 characters or more)
name = "Manish"  # <- Change your text here

# Write name in the center
t.penup()
t.goto(-270, 0)  # Move left to center long name
t.pendown()
t.color("cyan")
t.write(name, font=("Arial", 36, "bold"))

# Draw a big rainbow circle around the name
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

t.penup()
t.goto(0, -250)  # Bigger circle needs lower starting point
t.pendown()
t.width(10)

for color in colors:
    t.color(color)
    t.circle(300, 60)  # Increased radius to 300 for large name

# Hide turtle
t.hideturtle()

# Keep window open
turtle.done()
