from turtle import *

screensize(2000, 2000)
tracer(0)
speed(10000)
m = 15
pendown()
for i in range(2):
    fd(14 * m)
    left(270)
    back(12 * m)
    right(90)
penup()
fd(9 * m)
right(90)
back(7 * m)
left(90)
pendown()
for i in range(2):
    fd(13 * m)
    right(90)
    fd(6 * m)
    right(90)
penup()
for i in range(-30, 30):
    for j in range(-30, 30):
        goto(i * m, j * m)
        dot(5, "red")
done()
