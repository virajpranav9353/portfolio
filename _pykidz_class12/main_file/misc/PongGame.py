import turtle

# Screen setup
win = turtle.Screen()
win.title("Pong Game 🏓")
win.bgcolor("black")
win.setup(width=800, height=600)

# Left paddle
left = turtle.Turtle()
left.speed(0)
left.shape("square")
left.color("white")
left.shapesize(stretch_wid=6, stretch_len=1)
left.penup()
left.goto(-350, 0)

# Right paddle
right = turtle.Turtle()
right.speed(0)
right.shape("square")
right.color("white")
right.shapesize(stretch_wid=6, stretch_len=1)
right.penup()
right.goto(350, 0)

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = 2
ball.dy = -2

# Paddle movement functions
def left_up():
    y = left.ycor()
    if y < 250:
        left.sety(y + 20)

def left_down():
    y = left.ycor()
    if y > -250:
        left.sety(y - 20)

def right_up():
    y = right.ycor()
    if y < 250:
        right.sety(y + 20)

def right_down():
    y = right.ycor()
    if y > -250:
        right.sety(y - 20)

# Keyboard bindings
win.listen()
win.onkeypress(left_up, "w")
win.onkeypress(left_down, "s")
win.onkeypress(right_up, "Up")
win.onkeypress(right_down, "Down")

# Game loop
while True:
    win.update()

    # Move ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Bounce on top/bottom
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.dy *= -1

    # Bounce on paddles
    if (340 < ball.xcor() < 350) and (right.ycor() - 50 < ball.ycor() < right.ycor() + 50):
        ball.dx *= -1
    if (-350 < ball.xcor() < -340) and (left.ycor() - 50 < ball.ycor() < left.ycor() + 50):
        ball.dx *= -1

    # Reset if ball goes off screen
    if ball.xcor() > 390 or ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
