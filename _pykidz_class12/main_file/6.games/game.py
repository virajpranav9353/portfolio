import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Dodge the Falling Objects")
screen.setup(width=600, height=600)

# Create player (turtle)
player = turtle.Turtle()
player.shape("turtle")
player.color("green")
player.penup()
player.goto(0, -250)

# Create falling object
falling_object = turtle.Turtle()
falling_object.shape("circle")
falling_object.color("red")
falling_object.penup()
falling_object.goto(random.randint(-250, 250), 250)

# Movement functions
def move_left():
    if player.xcor() > -250:
        player.setx(player.xcor() - 20)

def move_right():
    if player.xcor() < 250:
        player.setx(player.xcor() + 20)

# Keyboard controls
screen.listen()
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")

# Main game loop
while True:
    falling_object.sety(falling_object.ycor() - 10)
    if falling_object.ycor() < -300:
        falling_object.goto(random.randint(-250, 250), 250)
    if player.distance(falling_object) < 20:
        print("Game Over!")
        break
    screen.update()

screen.mainloop()
