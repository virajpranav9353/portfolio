import turtle
import math

turtle.bgcolor("black")
turtle.pensize(1)
colors = ["yellow", "orange", "red", "blue", "green", "purple"]
turtle.speed(0)
for i in range(500):
    turtle.left(155)
    turtle.color(colors[i % len(colors)])
    turtle.forward(math.sqrt(i) * 10)
turtle.done()


