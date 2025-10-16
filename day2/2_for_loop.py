#  import turtle
# # Set up screen
# screen = turtle.Screen()
# screen.bgcolor("beige")
#
# # Create turtle
# venu = turtle.Turtle()
# venu.shape("turtle")
# venu.pensize(3)
# venu.color("orange")
#
# # Draw square (without for loop)
# venu.forward(100)
# venu.left(90)
# venu.forward(100)
# venu.left(90)
# venu.forward(100)
# venu.left(90)
# venu.forward(100)
#
# # Finish
# turtle.done()



import turtle

# Set up screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.pensize(3)
my_turtle.color("purple")

# Draw square (with for loop)
for _ in range(4):
    my_turtle.forward(100)
    my_turtle.left(90)

# Finish
turtle.done()

'''
import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create turtle
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.pensize(3)
my_turtle.color("brown")

# Draw 5 steps manually (no loop)
my_turtle.forward(50)
my_turtle.left(90)
my_turtle.forward(50)
my_turtle.right(90)

my_turtle.forward(50)
my_turtle.left(90)
my_turtle.forward(50)
my_turtle.right(90)

my_turtle.forward(50)
my_turtle.left(90)
my_turtle.forward(50)
my_turtle.right(90)

my_turtle.forward(50)
my_turtle.left(90)
my_turtle.forward(50)
my_turtle.right(90)

my_turtle.forward(50)
my_turtle.left(90)
my_turtle.forward(50)
my_turtle.right(90)

# Finish
turtle.done()
'''

# import turtle
#
# # Setup screen
# screen = turtle.Screen()
# screen.bgcolor("white")
#
# # Create turtle
# my_turtle = turtle.Turtle()
# my_turtle.shape("turtle")
# my_turtle.pensize(3)
# my_turtle.color("green")
#
# # Draw 5 steps using a loop
# for step in range(5):
#     my_turtle.forward(50)   # horizontal part
#     my_turtle.left(90)
#     my_turtle.forward(50)   # vertical part
#     my_turtle.right(90)
#
# # Finish
# turtle.done()


