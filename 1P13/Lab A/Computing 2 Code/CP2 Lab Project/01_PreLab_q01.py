""" 
ENG 1P13. Computing 2 Lab, Pre-Lab Debrief Exercise 1.

Write a program that takes a user input for the side length of a square, 
then draws a filled square of the size requested, centered perfectly in 
the graphic screen. 

McMaster, 2024"""

import turtle

# Constants
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Squares!"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle object
t = turtle.Turtle()

# Input for the side length of the square
x = screen.numinput("Config", "side-length?: ")

t.pencolor("Pink")
t.up()
t.goto(-int(x)/2, -int(x)/2)
t.down()
t.begin_fill()
t.fillcolor("Pink")
for i in range(4):
    t.forward(x)
    t.left(90)
t.end_fill()