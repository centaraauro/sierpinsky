import turtle
import random
import math
from PIL import Image

def midpoint(p1, p2):
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)

def sierpinski(points, depth, t, colors):
    if depth == 0:
        return
    
    # Рисуем текущий треугольник
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.color(colors[depth % len(colors)])
    t.begin_fill()
    for p in points:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()
    
    # Рекурсивно строим меньшие треугольники
    new_points = [
        [points[0], midpoint(points[0], points[1]), midpoint(points[0], points[2])],
        [points[1], midpoint(points[1], points[0]), midpoint(points[1], points[2])],
        [points[2], midpoint(points[2], points[0]), midpoint(points[2], points[1])]
    ]
    
    for np in new_points:
        sierpinski(np, depth - 1, t, colors)

def setup_turtle():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.title("Треугольник Серпинского")
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    return t, screen

def save_screenshot(filename="sierpinski.png"):
    try:
        ts = turtle.getscreen()
        canvas = ts.getcanvas()
        canvas.postscript(file="temp.eps")
        img = Image.open("temp.eps")
        img.save(filename, "PNG")
        print(f"Изображение сохранено: {filename}")
        import os
        os.remove("temp.eps")
    except Exception as e:
        print(f"Не удалось сохранить: {e}")

def main():
    print("Генератор треугольника Серпинского")
    try:
        depth = int(input("Глубина рекурсии (3-8, рекомендуется 6): ") or "6")
        depth = max(1, min(9, depth))
    except:
        depth = 6
    
    # Вершины большого треугольника
    size = 300
    p1 = (0, size * math.sqrt(3)/3)
    p2 = (-size/2, -size * math.sqrt(3)/3)
    p3 = (size/2, -size * math.sqrt(3)/3)
    points = [p1, p2, p3]
    
    # Градиент цветов
    colors = [
        "#FF0066", "#FF3366", "#FF6666", "#FF9966", 
        "#FFCC66", "#FFFF66", "#CCFF66", "#99FF66"
    ]
    
    t, screen = setup_turtle()
    t.penup()
    t.goto(0, -200)
    t.pendown()
    
    sierpinski(points, depth, t, colors)
    
    print("Фрактал готов! Нажмите Enter для выхода или 's' для сохранения...")
    choice = input().strip().lower()
    if choice == 's':
        save_screenshot()
    
    screen.exitonclick()

if __name__ == "__main__":
    main()
