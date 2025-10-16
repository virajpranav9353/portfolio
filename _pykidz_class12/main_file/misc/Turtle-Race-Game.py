import turtle
import random

# =============================
# SETUP: Create game screen
# =============================

# Create the main game window
screen = turtle.Screen()
screen.title("Automatic Turtle Race")
screen.bgcolor("lightgreen")  # Set background color

# =============================
# DRAW the finish line
# =============================

finish_line = 200  # X-coordinate of the finish line

# Create a turtle to draw the finish line
line = turtle.Turtle()
line.penup()
line.goto(finish_line, 150)  # Top of the line
line.pendown()
line.goto(finish_line, -150)  # Bottom of the line
line.hideturtle()  # Hide the turtle used for drawing

# =============================
# Create player turtles
# =============================

# Set custom names for each player
player1_name = "Leo the Blue"
player2_name = "Ruby the Red"

# Create Player 1
player1 = turtle.Turtle()
player1.color("blue")
player1.shape("turtle")
player1.penup()
player1.goto(-200, 50)  # Starting position

# Create Player 2
player2 = turtle.Turtle()
player2.color("red")
player2.shape("turtle")
player2.penup()
player2.goto(-200, -50)

# =============================
# LABELS: Name each turtle
# =============================

label = turtle.Turtle()
label.hideturtle()
label.penup()

# Write Player 1 name above their turtle
label.goto(-200, 70)
label.write(player1_name, align="center", font=("Arial", 12, "bold"))

# Write Player 2 name above their turtle
label.goto(-200, -30)
label.write(player2_name, align="center", font=("Arial", 12, "bold"))

# =============================
# Winner Announcement Display
# =============================

# Turtle for showing the winner text
announce = turtle.Turtle()
announce.hideturtle()
announce.penup()
announce.goto(0, 100)
announce.color("black")

# Optional: initial message
announce.write("Get ready...", align="center", font=("Arial", 16, "bold"))

# =============================
# GAME LOOP: Move turtles forward
# =============================

def race_step():
    # Move each player forward by a random amount
    player1.forward(random.randint(5, 20))
    player2.forward(random.randint(5, 20))

    # Check if Player 1 has won
    if player1.xcor() >= finish_line:
        announce.clear()
        announce.write(f"🏁 {player1_name} Wins!", align="center", font=("Arial", 20, "bold"))
        return  # Stop the game

    # Check if Player 2 has won
    elif player2.xcor() >= finish_line:
        announce.clear()
        announce.write(f"🏁 {player2_name} Wins!", align="center", font=("Arial", 20, "bold"))
        return

    # No winner yet, continue racing after 300ms
    screen.ontimer(race_step, 300)

# =============================
# START the race!
# =============================

announce.clear()  # Clear "Get ready..." text
race_step()       # Begin game loop

# =============================
# Mainloop to keep the window open
# =============================

screen.mainloop()
