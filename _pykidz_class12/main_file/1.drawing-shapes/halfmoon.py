import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")  # Blue sky background
screen.title("Half Moon in Blue Sky")

# Create turtle for moon
moon = turtle.Turtle()
moon.penup()
moon.goto(0, 0)
moon.color("white")
moon.begin_fill()
moon.circle(100)  # Full moon
moon.end_fill()

# Create turtle for the shadow to create half moon effect
shadow = turtle.Turtle()
shadow.penup()
shadow.goto(20, 0)  # Slightly to the right
shadow.color("black")
shadow.begin_fill()
shadow.circle(100)
shadow.end_fill()

# Hide turtles
moon.hideturtle()
shadow.hideturtle()

# Keep the window open
turtle.done()
