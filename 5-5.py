###
# Draws each of the figures (square, triangle, rectangle) twice,
# in different locations
#
import figures
import turtle

# Set up the screen
window = turtle.Screen()
window.bgcolor("lightgreen")

# Create the turtle
pen = turtle.Turtle()
pen.speed(5)

## Draw figures
#draw square1
figures.draw_square(pen,40)
######
pen.penup()
pen.goto(-100, 100)
pen.pendown()
#draw square2
figures.draw_square(pen,40)
#####
pen.penup()
pen.goto(-100, 200)
pen.pendown()
#draw traingle1
figures.draw_triangle(pen, 40)
#####
pen.penup()
pen.goto(-100, -100)
pen.pendown()
#draw traingle2
figures.draw_triangle(pen,40)
#####
pen.penup()
pen.goto(100, 100)
pen.pendown()
#draw rectangle1
figures.draw_rectangle(pen,40,50)
####
pen.penup()
pen.goto(100, 200)
pen.pendown()
#draw rectangle2
figures.draw_rectangle(pen,40,50)

# Hide the turtle and finish
pen.hideturtle()
window.mainloop()