import turtle
# ВОТ ТУТ МЫ ИМПОРТИРУЕМ ТВОЙ ФАЙЛ!
from friend_code import calculate_friend_cos
# 1. Получаем математику из нашего файла
sin_60, cos_60, sum_sq = calculate_trig(60)
sin_45, cos_45, _ = calculate_trig(45)

print(f"sin(60) = {sin_60:.2f}")
print(f"cos(60) = {cos_60:.2f}")
print(f"sin^2 + cos^2 = {sum_sq}") # Должно быть 1.0
print(f"sin(45) = {sin_45:.2f}")

# 2. Рисуем графику
t = turtle.Turtle()
t.speed(3)
R = 200

# Рисуем круг
t.penup()
t.goto(0, -R)
t.pendown()
t.color("blue")
t.circle(R)

# Координаты
x = cos_60 * R
y = sin_60 * R

# Рисуем треугольник
t.penup()
t.goto(0, 0)
t.pendown()

t.color("red")
t.goto(x, 0)

t.color("green")
t.goto(x, y)

t.color("black")
t.goto(0, 0)
# Считаем косинус через функцию "товарища"
friend_cos_60 = calculate_friend_cos(60)
print(f"Косинус 60 градусов (от товарища) = {friend_cos_60:.2f}")
turtle.done()