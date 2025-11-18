def draw_square(pen, lenght):
    import turtle

    # Set up the screen
    window = turtle.Screen()
    window.bgcolor("lightgreen")

    # Side length
    side_length = int(lenght)

    # Draw a square
    for i in range(4):
        pen.forward(side_length)
        pen.right(90)



def draw_triangle(pen, length):
    import math
    import turtle
    # Set up the screen
    window = turtle.Screen()
    window.bgcolor("lightgreen")


    # Side length
    side_length = int(length)

    # Draw a isosceles triangle
    pen.forward(side_length)
    pen.left(135)
    pen.forward(side_length*math.sqrt(2))
    pen.left(135)
    pen.forward(side_length)

#draw_triangle(40)
def draw_rectangle(pen, lenght_a, lenght_b):
    import turtle
    # Set up the screen
    window = turtle.Screen()
    window.bgcolor("lightgreen")


    # Draw a square
    pen.forward(lenght_a)
    pen.left(90)
    pen.forward(lenght_b)
    pen.left(90)
    pen.forward(lenght_a)
    pen.left(90)
    pen.forward(lenght_b)


