""" 
ENG 1P13. Computing 2 Lab, Pre-Lab Debrief Exercise 2.

Write a program to draw a face of a clock.

TIP: Use the turtle’s stamp method to place an image of the turtle on the 
screen using its current location and heading. 
PRO TIP: Avoid the use of numeric literals (numbers) in your program by 
using constants to configure the clock’s appearance. 


McMaster, 2024"""

import turtle

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Clocks!"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle object
t = turtle.Turtle()

t.shape("turtle")

for i in range(12):
    t.up()
    t.forward(100)
    t.down()
    t.stamp()
    t.up()
    t.back(100)
    t.left(30)
    
t.up()
t.goto(0, -130)
t.down()
t.circle(130)
t.hideturtle()