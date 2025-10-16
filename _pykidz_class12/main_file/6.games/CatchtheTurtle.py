import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Catch the Turtle Game")

# Create the turtle (the one to be caught)
catch_turtle = turtle.Turtle()
catch_turtle.shape("turtle")
catch_turtle.color("green")
catch_turtle.penup()

# Create the score display turtle
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 200)
score_display.color("black")

# Initialize score
score = 0

# Function to move the turtle to a random position
def move_turtle():
    global score
    # Move the turtle to a random position
    x = random.randint(-200, 200)
    y = random.randint(-200, 200)
    catch_turtle.goto(x, y)

# Function to update the score and display it on the screen
def update_score():
    score_display.clear()  # Clear previous score
    score_display.write(f"Score: {score}", align="center", font=("Arial", 16, "normal"))

# Function to handle mouse click
def on_click(x, y):
    global score
    if catch_turtle.distance(x, y) < 20:  # Check if the player clicked on the turtle
        score += 1
        move_turtle()
        update_score()  # Update and display the new score

# Start the game by moving the turtle
move_turtle()

# Set the click event
screen.onclick(on_click)

# Main game loop
screen.mainloop()
