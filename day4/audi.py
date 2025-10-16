import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("audi")

a = turtle.Turtle()
a.color("white")
a.pensize(10)
a.penup()
a.goto(-150,0)
a.pendown()
a.circle(100)
a.hideturtle()

b = turtle.Turtle()
b.color("white")
b.pensize(10)
b.penup()
b.goto(-10,0)
b.pendown()
b.circle(100)
b.hideturtle()

c = turtle.Turtle()
c.color("white")
c.pensize(10)
c.penup()
c.goto(140,0)
c.pendown()
c.circle(100)
c.hideturtle()

d = turtle.Turtle()
d.color("white")
d.pensize(10)
d.penup()
d.goto(280,0)
d.pendown()
d.circle(100)
d.hideturtle()

turtle.done()


# import turtle
#
# t = turtle.Turtle()
# screen = turtle.Screen()
# screen.bgcolor("black")
# t.speed(0)
# t.pensize(10)
#
# colors = ["red","pink","yellow","purple","orange"]
#
# for i in range(45):
#     t.color(colors[i % len(colors)])
#     t.circle(100)
#     t.left(140)
#     t.forward(200)
#     t.left(140)
#
# turtle.done()