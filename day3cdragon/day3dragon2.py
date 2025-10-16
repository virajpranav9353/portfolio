import turtle

screen = turtle.Screen()
screen.title("half moon")
screen.bgcolor("black")

t = turtle.Turtle()
t.penup()
t.goto(0,0)
t.color("white")
t.begin_fill()
t.circle(100)
t.end_fill()



d = turtle.Turtle()
d.penup()
d.goto(20,0)
d.color("black")
d.begin_fill()
d.circle(100)
d.end_fill()


t.hideturtle()
d.hideturtle()


turtle.done()