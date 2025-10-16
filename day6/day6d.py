import turtle
import math

# Screen setup
screen = turtle.Screen()
screen.bgcolor("light blue")

# Turtle setup
pen = turtle.Turtle()
pen.pensize(10)
pen.color("silver", "gold")  # Border: black, Fill: yellow
pen.speed(0)

# Function to get 10 points (outer and inner) for a 5-pointed star
def get_star_points(center_x, center_y, outer_radius):
    points = []
    angle = 90  # Start from top
    for i in range(10):
        r = outer_radius if i % 2 == 0 else outer_radius * math.cos(math.radians(36)) / math.cos(math.radians(72))
        x = center_x + r * math.cos(math.radians(angle))
        y = center_y + r * math.sin(math.radians(angle))
        points.append((x, y))
        angle -= 36
    return points

# Draw and fill the star
star_points = get_star_points(0, 0, 100)

pen.penup()
pen.goto(star_points[0])
pen.begin_fill()
pen.pendown()
for pt in star_points[1:] + [star_points[0]]:
    pen.goto(pt)
pen.end_fill()
pen.hideturtle()

# Done
turtle.done()

# TODO: LIST  PROGRAMS

## TODO: 1
# anime_lists = ["pokemon", "demon slayer", "naruto", "one piece"]
#
# anime = float(input("enter your favourite anime"))
# print(type(anime))
# print(type(anime_lists))
# anime_lists.append(anime)
# print(anime_lists)
# for anime in anime_lists:
#     print("---<3 i love ",anime)

# #TODO:  2
# family = ["father","mother","sister","brother"]
# family.append("me")
#
# print("family_lists")
# for members in family:
#     print("*",family)

# #TODO:  3
#
# me = ["i love "]
# me.append("you")
# print( me)

