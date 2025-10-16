import turtle
import math
turtle.bgcolor("black")
turtle.pensize(1)
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
turtle.speed(0)
for i in range(500):
    turtle.color(colors[i % 10])
    turtle.forward(math.sqrt(i) * 10)
    turtle.left(45)
turtle.done()

