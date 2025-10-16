
'''  
          ↑ y-axis (positive)
          |
     Q2   |   Q1
          |
←---------0----------→ x-axis (positive)
          |
     Q3   |   Q4
          |
          ↓ y-axis (negative)

Quadrant 1 (Q1): (+x, +y) — top right

Quadrant 2 (Q2): (−x, +y) — top left

Quadrant 3 (Q3): (−x, −y) — bottom left

Quadrant 4 (Q4): (+x, −y) — bottom right
'''
'''
import turtle

screen = turtle.Screen()
screen.bgcolor("lightyellow")

t = turtle.Turtle()
t.shape("turtle")
t.color("blue")
t.pensize(2)

# Go to different coordinates
positions = [
    (0, 0),       # Center
    (100, 100),   # Q1
    (-100, 100),  # Q2
    (-100, -100), # Q3
    (100, -100),  # Q4
]

# Draw points at each coordinate
for x, y in positions:
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.dot(10, "red")  # Draw a red dot
    t.write(f"({x}, {y})", font=("Arial", 10, "normal"))

# Finish
turtle.done()
'''

import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create turtle
t = turtle.Turtle()
t.shape("turtle")
t.color("blue")
t.pensize(2)

# 1. Go to center
t.penup()
t.goto(0, 0)
t.pendown()
t.dot(10, "red")
t.write("(0, 0) Center", font=("Arial", 10, "normal"))

# 2. Go to top right corner
t.penup()
t.goto(100, 100)
t.pendown()
t.dot(10, "green")
t.write("(100, 100)", font=("Arial", 10, "normal"))

# 3. Go to bottom left corner
t.penup()
t.goto(-100, -100)
t.pendown()
t.dot(10, "orange")
t.write("(-100, -100)", font=("Arial", 10, "normal"))

# Finish
turtle.done()
