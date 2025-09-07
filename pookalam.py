import turtle
import math

maveli = turtle.Turtle()

maveli.speed(100)

def draw_circle(radius, color):
    maveli.penup()
    maveli.goto(0, -radius)
    maveli.pendown()
    maveli.color(color)
    maveli.begin_fill()
    maveli.circle(radius)
    maveli.end_fill()

def draw_petal(radius, extent):
    maveli.circle(radius, extent)
    maveli.left(180 - extent)

    maveli.circle(radius, extent)
    maveli.left(180 - extent)

def draw_flower(petals, radius, extent, color):
    maveli.color(color)

    maveli.begin_fill()
    for i in range(petals):
        draw_petal(radius, extent)
        maveli.right(360 / petals)
    maveli.end_fill()

def draw_ellipse_at(maveli, cx, cy, a, b, rotation_deg, color):
    angle_rad = math.radians(rotation_deg)
    maveli.penup()

    x = a * math.cos(0)
    y = b * math.sin(0)
    xr = x * math.cos(angle_rad) - y * math.sin(angle_rad)
    yr = x * math.sin(angle_rad) + y * math.cos(angle_rad)

    maveli.goto(cx + xr, cy + yr)
    maveli.pendown()
    maveli.color(color)
    maveli.begin_fill()
    for deg in range(361):
        rad = math.radians(deg)
        x = a * math.cos(rad)
        y = b * math.sin(rad)
        xr = x * math.cos(angle_rad) - y * math.sin(angle_rad)
        yr = x * math.sin(angle_rad) + y * math.cos(angle_rad)
        maveli.goto(cx + xr, cy + yr)
    maveli.end_fill()
    maveli.penup()

def edge_leaves(center_radius, petal_radius, extent, count, color):
    start_pos = maveli.pos()
    start_heading = maveli.heading()

    for i in range(count):
        angle_deg = i * (360 / count)
        angle_rad = math.radians(angle_deg)

        cx = center_radius * math.cos(angle_rad)
        cy = center_radius * math.sin(angle_rad)

        maveli.penup()
        maveli.goto(cx, cy)
        maveli.setheading(angle_deg)
        maveli.pendown()

        maveli.color(color)
        maveli.begin_fill()
        draw_petal(petal_radius, extent)
        maveli.end_fill()

    maveli.penup()
    maveli.goto(start_pos)
    maveli.setheading(start_heading)
    maveli.pendown()

#start drawing

edge_leaves(center_radius=210, petal_radius=50, extent=60, count=24, color="#085e24")

draw_circle(210, "#093d0f")
draw_circle(200, "#db300d")

maveli.penup()
maveli.goto(0, 0)
maveli.pendown()

maveli.left(75)
draw_flower(12, 180, 60, "#fad902")
maveli.right(75)

a = 40
b = 20
ellipse_ring_radius = 100
ellipse_count = 12

for i in range(ellipse_count):
    angle_deg = i * (360 / ellipse_count)
    cx = ellipse_ring_radius * math.cos(math.radians(angle_deg))
    cy = ellipse_ring_radius * math.sin(math.radians(angle_deg))
    draw_ellipse_at(maveli, cx, cy, a, b, angle_deg, "#ea9306")

maveli.penup()
maveli.goto(0, 0)
maveli.pendown()

radius = 70
num_circles = 6
angle = 360 / num_circles

maveli.color("#f35500")

maveli.begin_fill()
for _ in range(num_circles):
    maveli.circle(radius)
    maveli.right(angle)
maveli.end_fill()


draw_circle(120, "#093d0f")
draw_circle(110, "#ecc309")

maveli.penup()
maveli.goto(0, 0)
maveli.pendown()

draw_flower(12, 100, 60, "pink")

maveli.penup()
maveli.goto(0, 0)
maveli.pendown()
maveli.left(12.5)

draw_flower(12, 50, 60, "#fc0547")

maveli.right(12.5)

draw_circle(20, "#f2edb2")
draw_circle(10, "#093d0f")

maveli.hideturtle()
turtle.done()