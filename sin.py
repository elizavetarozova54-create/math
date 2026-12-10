import turtle
import math

angle_deg = 60
angle_rad = math.radians(angle_deg)

sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)

sin_sq = math.pow(sin_val, 2)
cos_sq = math.pow(cos_val, 2)

print(f"sin(60) = {sin_val:.2f}")
print(f"cos(60) = {cos_val:.2f}")
print(f"sin^2 + cos^2 = {sin_sq + cos_sq}") 

sin_45 = math.sin(math.radians(45))
print(f"sin(45) = {sin_45:.2f}")

t = turtle.Turtle()
t.speed(3)
R = 200 

t.penup()
t.goto(0, -R)
t.pendown()
t.color("blue")
t.circle(R)

x = cos_val * R
y = sin_val * R


t.penup()
t.goto(0, 0)
t.pendown()

t.color("red")
t.goto(x, 0)

t.color("green")
t.goto(x, y)

t.color("black")
t.goto(0, 0)

turtle.done()
