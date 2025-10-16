import turtle
screen = turtle.Screen()
t = turtle.Turtle()
screen.bgcolor("black")
t.speed(0)
t.hideturtle()
colors = ["red","pink","yellow","purple","orange"]

for i in range(150):
    t.color(colors[i % len(colors)])
    t.forward(100)
    t.left(100)
    t.circle(80)

    for i in range(20):
        t.forward(200)
        t.left(90)





turtle.done()


