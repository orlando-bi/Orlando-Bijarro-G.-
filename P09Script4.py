#Orlando Bijarro Galicia
from turtle import *
from colorsys import *

bgcolor("black")
speed(0)
pensize(3)

h = 0

def cambiar_color():
    global h
    color(hsv_to_rgb(h, 1, 1))
    h += 0.02

def linea(x1, y1, x2, y2):
    penup()
    goto(x1, y1)
    pendown()
    goto(x2, y2)

# O
cambiar_color()
penup()
goto(-300, 0)
pendown()
circle(50)

# R
cambiar_color()
linea(-200, 100, -200, -100)
linea(-200, 100, -150, 100)
linea(-200, 0, -150, 0)
linea(-150, 100, -150, 0)
linea(-200, 0, -150, -100)

# L
cambiar_color()
linea(-120, 100, -120, -100)
linea(-120, -100, -70, -100)

# A
cambiar_color()
linea(-40, -100, -15, 100)
linea(10, -100, -15, 100)
linea(-30, 0, 0, 0)

# N
cambiar_color()
linea(40, -100, 40, 100)
linea(40, 100, 90, -100)
linea(90, -100, 90, 100)

# D
cambiar_color()
linea(120, 100, 120, -100)
linea(120, 100, 170, 50)
linea(170, 50, 170, -50)
linea(170, -50, 120, -100)

# O
cambiar_color()
penup()
goto(230, 0)
pendown()
circle(50)

hideturtle()
done()