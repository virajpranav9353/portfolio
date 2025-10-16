import turtle

screen = turtle.Screen()
screen.title("Etch-A-Sketch")
etch = turtle.Turtle()
etch.pensize(3)

# Movement functions
def move_forward():
    etch.forward(10)

def move_backward():
    etch.backward(10)

def turn_left():
    etch.left(15)

def turn_right():
    etch.right(15)

def clear_screen():
    etch.clear()
    etch.penup()
    etch.home()
    etch.pendown()

# Key bindings
screen.listen()
screen.onkey(move_forward, "Up")
screen.onkey(move_backward, "Down")
screen.onkey(turn_left, "Left")
screen.onkey(turn_right, "Right")
screen.onkey(clear_screen, "c")

screen.mainloop()
