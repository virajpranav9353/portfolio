import turtle
import time

# Set up screen
screen = turtle.Screen()
screen.title("🕒 Digital Clock")
screen.bgcolor("black")

# Create turtle for writing time
clock_turtle = turtle.Turtle()
clock_turtle.color("cyan")
clock_turtle.hideturtle()
clock_turtle.penup()
clock_turtle.goto(0, 0)

# Clock display loop
def draw_clock():
    while True:
        clock_turtle.clear()
        current_time = time.strftime("%H:%M:%S")  # Format: Hours:Minutes:Seconds
        clock_turtle.write(current_time, align="center", font=("Arial", 60, "bold"))
        time.sleep(1)

draw_clock()
