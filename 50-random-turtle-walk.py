import turtle
import random

def still_in_screen(the_window, the_turtle):
    '''Returns True if the_turtle is within the_window.
       False if it falls off the edge.'''
    left = the_window.window_width()/-2
    right = the_window.window_width()/2
    top = the_window.window_height()/2
    bottom = the_window.window_height()/-2
    
    x = the_turtle.xcor()
    y = the_turtle.ycor()
    
    return x > left and x < right and y < top and y > bottom

#setup screen and turtle
canvas = turtle.Screen()
parker = turtle.Turtle()
parker.shape("turtle")
parker.color("green")
parker.pensize(3)
parker.speed(0)

#random walk
while still_in_screen(canvas, parker):
    movement = ["left", "right", "forward"]
    move = random.choice(movement)
    if move == "left":
        parker.left(90)
    elif move == "right":
        parker.right(90)
    parker.forward(15)

print("I'm off the screen!")