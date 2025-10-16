import turtle
import random  # 🌀 This is for adding fun randomness in how far each turtle moves

# 🖥️ Set up the game window
screen = turtle.Screen()  # Create a window for the game
screen.title("🐢 Turtle Race Game")  # Title of the window
screen.bgcolor("lightblue")  # Set background color
screen.setup(width=800, height=600)  # Set window size

# 🏁 Draw the race track
track = turtle.Turtle()  # Create a turtle to draw the race track
track.speed(0)  # Fastest drawing speed
track.penup()  # Don't draw lines while moving to start position
track.goto(-350, 250)  # Move to the top-left corner of the screen
track.pendown()  # Start drawing
track.color("black")  # Track color

# 🪜 Create 15 vertical lines (steps) in the race track
for step in range(15):
    track.write(step, align='center')  # Write step number
    track.right(90)  # Turn the turtle to draw downwards
    track.forward(250)  # Draw the vertical line
    track.backward(250)  # Go back to where it started
    track.left(90)  # Turn turtle back to original direction
    track.forward(50)  # Move to the right for the next step

track.hideturtle()  # Hide the track drawing turtle (we don't need it anymore)

# 🐢 Create turtle racers with 5 different colors
colors = ["red", "blue", "green", "orange", "purple"]
turtles = []  # This will hold our 5 turtle racers

start_y = 200  # Starting Y position for the top turtle

for i in range(5):
    racer = turtle.Turtle(shape="turtle")  # Create a turtle shaped like a turtle
    racer.color(colors[i])  # Give it a unique color
    racer.penup()  # Don't draw when moving to the start
    racer.goto(-350, start_y - i * 100)  # Position turtles one below the other
    racer.pendown()  # Ready to draw if needed (not required here)
    turtles.append(racer)  # Add turtle to the list

# 🔁 Set up the race start logic
is_race_on = False  # At first, the race is not started

# ✅ Function to begin the race when SPACE is pressed
def start_race():
    global is_race_on  # We need to change this variable from inside the function
    is_race_on = True  # Start the race!

# 🎮 Tell kids to press the SPACE key to start the race
screen.listen()  # Make the screen ready to listen to key presses
screen.onkey(start_race, "space")  # When space key is pressed, start the race

# 🔁 Keep running the game loop
while True:
    if is_race_on:
        for t in turtles:
            t.forward(random.randint(1, 6))  # Each turtle moves a random step forward
            if t.xcor() >= 350:  # If a turtle reaches or crosses the finish line
                winner_color = t.pencolor()  # Get the winning turtle's color
                is_race_on = False  # Stop the race

                # 🏆 Show the winning message
                announcer = turtle.Turtle()
                announcer.hideturtle()
                announcer.penup()
                announcer.goto(0, 0)
                announcer.write(f"🎉 {winner_color.capitalize()} Turtle Wins!",
                                align="center", font=("Arial", 24, "bold"))
                break  # Exit the loop after announcing the winner

    screen.update()  # Keep updating the screen every time
