import turtle

t = turtle.Turtle()
t.speed(3)

# Draw house base
t.penup()
t.goto(-100, -100)
t.pendown()
t.color("lightgreen")
t.begin_fill()
for _ in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()

# Draw roof base
t.color("purple")
t.begin_fill()
t.penup()
t.goto(-100, 100)
t.pendown()
t.goto(0, 200)
t.goto(100, 100)
t.goto(-100, 100)
t.end_fill()

# Draw door
t.penup()
t.goto(-30, -100)
t.pendown()
t.color("brown")
t.begin_fill()
for _ in range(2):
    t.forward(60)
    t.left(90)
    t.forward(100)
    t.left(90)
t.end_fill()

# Draw stairs leading up to the door (side view)
t.color("gray")
step_width = 20
step_height = 10
start_x = -90
start_y = -160
num_steps = 6
# Draw stairs facing the user (front view, stacked rectangles)
t.color("gray")
step_width = 60
step_height = 10
start_x = -30
start_y = -100 - step_height  # just below the door
num_steps = 6


for i in range(num_steps):
    x = start_x - (i * 2)      # optionally reduce width slightly for a 3D feel
    y = start_y - (i * step_height)
    current_width = step_width + (i * 4)  # widen each lower step slightly
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    for _ in range(2):
        t.forward(current_width)
        t.right(90)
        t.forward(step_height)
        t.right(90)
    t.end_fill()


# Draw left window
t.penup()
t.goto(-80, 0)
t.pendown()
t.color("skyblue")
t.begin_fill()
for _ in range(4):
    t.forward(40)
    t.left(90)
t.end_fill()

# Cross lines for left window
t.color("black")
t.penup()
t.goto(-80, 20)
t.pendown()
t.forward(40)
t.penup()
t.goto(-60, 0)
t.left(90)
t.pendown()
t.forward(40)

# Draw right window
t.right(90)
t.penup()
t.goto(40, 0)
t.pendown()
t.color("skyblue")
t.begin_fill()
for _ in range(4):
    t.forward(40)
    t.left(90)
t.end_fill()

# Cross lines for right window
t.color("black")
t.penup()
t.goto(40, 20)
t.pendown()
t.forward(40)
t.penup()
t.goto(60, 0)
t.left(90)
t.pendown()
t.forward(40)

t.hideturtle()
turtle.done()
