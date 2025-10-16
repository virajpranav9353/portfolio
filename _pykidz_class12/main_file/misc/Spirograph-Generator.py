import turtle
import colorsys

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

hue = 0
turtle.colormode(255)

for i in range(360):
    color = colorsys.hsv_to_rgb(hue, 1, 1)
    t.pencolor(int(color[0]*255), int(color[1]*255), int(color[2]*255))
    t.circle(100)
    t.left(1)
    hue += 0.002

turtle.done()
