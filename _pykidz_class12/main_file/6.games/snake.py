import turtle
import time
import random

# Set up the screen
screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)  # Turns off automatic screen updates

# Snake initial settings
snake = []
snake_length = 1

# Create the head of the snake
head = turtle.Turtle()
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "Stop"
snake.append(head)

# Food for the snake
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Set up the scoring
score = 0
high_score = 0

# Display the score on the screen
score_display = turtle.Turtle()
score_display.speed(0)
score_display.color("white")
score_display.penup()
score_display.hideturtle()
score_display.goto(0, 260)
score_display.write(f"Score: {score} High Score: {high_score}", align="center", font=("Courier", 24, "normal"))

# Movement functions
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

# Move the snake in the current direction
def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# Keyboard bindings (using arrow keys)
screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

# Main game loop
while True:
    screen.update()  # Update the screen
    
    # Check for collision with the border
    if abs(head.xcor()) > 290 or abs(head.ycor()) > 290:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "Stop"
        
        # Reset the snake
        for segment in snake:
            segment.goto(1000, 1000)
        snake.clear()
        snake.append(head)
        snake_length = 1
        score = 0
        
        # Reset the score display
        score_display.clear()
        score_display.write(f"Score: {score} High Score: {high_score}", align="center", font=("Courier", 24, "normal"))
    
    # Check for collision with food
    if head.distance(food) < 20:
        # Move the food to a random location
        food.goto(random.randint(-270, 270), random.randint(-270, 270))
        
        # Add a segment to the snake
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        snake.append(new_segment)
        snake_length += 1
        score += 10
        
        # Update the score display
        if score > high_score:
            high_score = score
        score_display.clear()
        score_display.write(f"Score: {score} High Score: {high_score}", align="center", font=("Courier", 24, "normal"))
    
    # Move the end segments first in reverse order
    for i in range(snake_length - 1, 0, -1):
        x = snake[i - 1].xcor()
        y = snake[i - 1].ycor()
        snake[i].goto(x, y)
    
    # Move the head
    if snake_length > 1:
        x = head.xcor()
        y = head.ycor()
        snake[0].goto(x, y)
    
    move()
    
    # Check for collision with itself
    for segment in snake[1:]:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "Stop"
            
            # Reset the snake
            for segment in snake:
                segment.goto(1000, 1000)
            snake.clear()
            snake.append(head)
            snake_length = 1
            score = 0
            
            # Reset the score display
            score_display.clear()
            score_display.write(f"Score: {score} High Score: {high_score}", align="center", font=("Courier", 24, "normal"))
    
    time.sleep(0.1)  # Control the speed of the game

screen.mainloop()
