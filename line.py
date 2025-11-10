import turtle
import random
import math



def stop():
    turtle.bye()


def prepare_turtle_canvas():
    turtle.setup(1024, 768)
    turtle.bgcolor(0.2, 0.2, 0.2)
    turtle.penup()
    turtle.hideturtle()
    turtle.shape('arrow')
    turtle.shapesize(2)
    turtle.pensize(5)
    turtle.color(1, 0, 0)
    turtle.speed(100)
    turtle.goto(-500, 0)
    turtle.pendown()
    turtle.goto(480, 0)
    turtle.stamp()
    turtle.penup()
    turtle.goto(0, -360)
    turtle.pendown()
    turtle.goto(0, 360)
    turtle.setheading(90)
    turtle.stamp()
    turtle.penup()
    turtle.home()

    turtle.shape('circle')
    turtle.pensize(1)
    turtle.color(0, 0, 0)
    turtle.speed(50)

    turtle.onkey(stop, 'Escape')
    turtle.listen()


def draw_point(p):
    """랜덤 색상의 점 하나 찍기"""
    turtle.goto(p)
    turtle.dot(6, random.random(), random.random(), random.random())

def draw_hypotrochoid(a, b, k):
    for i in range(0, 361):  # 0~360도
        t = math.radians(i * k)
        x = (a - b) * math.cos(t) + b * math.cos(t * (a/b - 1))
        y = (a - b) * math.sin(t) - b * math.sin(t * (a/b - 1))
        draw_point((x, y))

# 실행
prepare_turtle_canvas()

# k = a/b = 4 → 마름모 모양
a = 200
b = 50
k = a / b
draw_hypotrochoid(a, b, k)

turtle.done()
