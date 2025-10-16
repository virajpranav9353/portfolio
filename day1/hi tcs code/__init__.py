import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.pensize(5)
t.speed(3)

# Define colors for each letter
colors = ["red", "orange", "yellow", "green", "blue"]

# Function to write a letter with style
def write_letter(letter, x, y, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.write(letter, font=("Times new roman ", 100, "bold"))

# Function to draw exclamation mark
def draw_exclamation(x, y, color):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.pendown()
    t.setheading(90)
    t.forward(40)
    t.penup()
    t.goto(x, y - 20)
    t.dot(10)

# Draw each letter with creative spacing and color
write_letter("H", -250, 0, colors[0])
write_letter("I", -150, 0, colors[1])
write_letter("T", -50, 0, colors[2])
write_letter("C", 30, 0, colors[3])
write_letter("S", 120, 0, colors[4])

# Optional: Add exclamation


t.hideturtle()
turtle.done()

