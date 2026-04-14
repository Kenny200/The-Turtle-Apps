import turtle
import random

my_colors = ["red", "orange", "yellow", "green", "blue", "purple"]

t = turtle.Turtle()

t.speed(11)
for i in range(36):
    t.pencolor(my_colors[ i % len(my_colors)])   
    for j in range(5):
        t.forward(100)
        t.right(144)

    t.right(10)


turtle.done()
