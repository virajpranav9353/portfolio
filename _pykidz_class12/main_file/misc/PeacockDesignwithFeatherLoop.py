import turtle
import colorsys

# Setup
screen = turtle.Screen()
screen.bgcolor("black")
peacock = turtle.Turtle()
peacock.speed(0)
peacock.width(2)

# Feather colors using HSV
colors = []
hue = 0.4  # greenish-blue
for i in range(36):
    col = colorsys.hsv_to_rgb(hue, 1, 1)
    colors.append((int(col[0]*255), int(col[1]*255), int(col[2]*255)))
    hue += 0.01

turtle.colormode(255)

# Draw peacock feathers
for i in range(36):
    peacock.penup()
    peacock.goto(0, 0)
    peacock.pendown()
    peacock.color(colors[i])
    peacock.circle(100)
    peacock.right(10)

# Draw peacock body
peacock.penup()
peacock.goto(0, -40)
peacock.setheading(0)
peacock.color("blue")
peacock.begin_fill()
peacock.circle(40)
peacock.end_fill()

# Head
peacock.goto(0, 20)
peacock.begin_fill()
peacock.circle(15)
peacock.end_fill()

# Eye
peacock.penup()
peacock.goto(5, 30)
peacock.dot(5, "white")

# Beak
peacock.goto(15, 25)
peacock.color("orange")
peacock.pendown()
peacock.begin_fill()
peacock.goto(30, 20)
peacock.goto(15, 15)
peacock.goto(15, 25)
peacock.end_fill()

# Hide turtle
peacock.hideturtle()
turtle.done()
