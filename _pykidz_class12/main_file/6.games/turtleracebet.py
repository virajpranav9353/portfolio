# Import the turtle and random libraries
import turtle
import random

# 🖥️ Setup the screen (game window)
screen = turtle.Screen()                            # Create a window
screen.title("Turtle Race with Bets")               # Set the window title
screen.setup(width=800, height=600)                 # Set the size of the window

# 🎯 Ask the player to bet on a turtle color
bet = screen.textinput("Make your bet",             # Show a textbox to enter guess
           "Which turtle will win? (red/blue/green/orange/purple): ").lower()

# 🐢 List of turtle colors
colors = ["red", "blue", "green", "orange", "purple"]
racers = []                                         # Empty list to store turtle racers
start_y = 200                                       # Starting Y position for the top turtle

# 🐢 Create and position each turtle
for i, color in enumerate(colors):                  # Loop through each color
    racer = turtle.Turtle(shape="turtle")           # Create a turtle
    racer.color(color)                              # Set turtle color
    racer.penup()                                   # Don’t draw lines when moving to start
    racer.goto(-350, start_y - i * 100)             # Place turtle at the left, spaced out vertically
    racers.append(racer)                            # Add turtle to the list of racers

# 🏁 Start the race!
winner = None                                       # We don't know the winner yet
while not winner:                                   # Keep looping until we get a winner
    for r in racers:                                # Let each turtle take a turn
        r.forward(random.randint(1, 10))            # Move turtle forward a random distance (1 to 10)
        if r.xcor() >= 350:                         # If the turtle reaches the finish line
            winner = r.pencolor()                   # Set that turtle’s color as the winner
            break                                   # Stop the race

# 🎉 Show the result
announce = turtle.Turtle(visible=False)             # Create a turtle to display text (invisible)
announce.penup()
announce.goto(0, 0)                                 # Move to the center of the screen

# ✨ Show a win or lose message based on the bet
if bet == winner:                                   # If your guessed color matches the winner
    announce.write(f"🎉 You won! {winner.capitalize()} turtle won!",
                   align="center", font=("Arial", 24, "bold"))
else:                                               # If your guess was wrong
    announce.write(f"😢 You lost! {winner.capitalize()} turtle won!",
                   align="center", font=("Arial", 24, "bold"))

# 👆 Click the screen to close the game window
screen.exitonclick()
