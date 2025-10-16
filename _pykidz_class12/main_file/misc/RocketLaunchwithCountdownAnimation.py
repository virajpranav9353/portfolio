import turtle
import time

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("🚀 Rocket Launch Animation")

# Create rocket turtle
rocket = turtle.Turtle()
rocket.shape("square")
rocket.color("white")
rocket.shapesize(stretch_wid=1, stretch_len=3)
rocket.penup()
rocket.goto(0, -200)

# Create countdown writer
counter = turtle.Turtle()
counter.hideturtle()
counter.color("white")
counter.penup()
counter.goto(0, 100)
counter.hideturtle()

# Countdown sequence
for i in range(5, 0, -1):
    counter.clear()
    counter.write(str(i), align="center", font=("Arial", 60, "bold"))
    time.sleep(1)

counter.clear()
counter.write("Lift Off!", align="center", font=("Arial", 40, "bold"))
time.sleep(1)
counter.clear()

# Rocket launch animation
for _ in range(50):
    y = rocket.ycor()
    rocket.sety(y + 5)
    time.sleep(0.05)

# Show message
counter.goto(0, 100)
counter.write("🚀 Mission Successful!", align="center", font=("Arial", 24, "bold"))

turtle.done()
