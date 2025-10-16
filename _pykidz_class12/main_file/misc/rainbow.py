import turtle

t = turtle.Turtle()
turtle.bgcolor("black")
t.width(2)
t.speed(0)

colors = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(100):
    t.pencolor(colors[i % 6])
    t.forward(i * 3)
    t.right(59)

turtle.done()
