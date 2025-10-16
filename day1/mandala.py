import turtle

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.width(4)

colors = ["orange","yellow","blue","purple","green","red"]

for i in range(50):
    t.color(colors[i % len(colors)])
    t.circle(100)
    t.forward(100)
    t.left(50)
    t.right(100)

t.hideturtle()
turtle.done()



