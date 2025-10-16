import turtle
import random
import time

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("🎆 Happy Independence Day 🇮🇳")

# Create turtle for fireworks
fire = turtle.Turtle()
fire.speed(0)
fire.hideturtle()
turtle.colormode(255)

# Colors of Indian flag
colors = [(255, 128, 0), (255, 255, 255), (0, 128, 0)]

# Function to draw a single firework burst
def firework(x, y, color):
    fire.penup()
    fire.goto(x, y)
    fire.pendown()
    fire.color(color)
    for _ in range(36):
        fire.forward(50)
        fire.backward(50)
        fire.right(10)

# Create random tricolor fireworks
for _ in range(10):
    x = random.randint(-300, 300)
    y = random.randint(0, 250)
    color = random.choice(colors)
    firework(x, y, color)
    time.sleep(0.2)

# Display message
text = turtle.Turtle()
text.hideturtle()
text.penup()
text.goto(0, -200)
text.color("white")
text.write("🎉 Happy Independence Day 🇮🇳", align="center", font=("Arial", 24, "bold"))

turtle.done()
