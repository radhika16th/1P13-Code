""" 
ENG 1P13. Computing 3 Lab, Workout Exercise 3.

Modify the provided drawFivePointStar so that you can send in the side length 
of the star as a parameter.

Write a function drawStarField(t, num) that uses turtle t to draw num stars 
using the modified function. Each star should be in a randomly determined x 
and y location, should be a random size, and should be drawn in a randomly 
determined shade of gray (use random.random to get a value from 0 to 1 then 
use that value as the red, green, and blue component of the color to get a 
grayscale value).

Tip: Bracket your drawing code with screen.tracer(0) and screen.update() or 
be prepared to wait for a long time!

Tip: Test your change to drawFivePointStar first. Then test drawStarField 
with one star, then maybe 5, then when it seems to be working, try 1000.

McMaster, 2024"""

import turtle
import random

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "My First Turtle Program"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)
screen.bgcolor("black")

# Create the turtle object
t = turtle.Turtle()

# Start of your code
# ------------------
def drawFivePointStar(t, sideLen):
    for i in range(5):
        t.forward(sideLen)
        t.left(216)
        
def drawStarField(t, num):
    for i in range(num):
        x = random.randint(-SCREEN_WIDTH/2, SCREEN_WIDTH/2)
        y = random.randint(-SCREEN_HEIGHT/2, SCREEN_HEIGHT/2)
        color = random.randint(0, 1)
        
        t.penup()
        t.goto(x, y)
        t.fillcolor(color, color, color)
        t.pendown()
        drawFivePointStar(t, random.randint(5, 10))

screen.tracer(0)
drawStarField(t, 1000)

# ------------------
# End of your code

# Make a clean exit
screen.exitonclick() 
turtle.done()


####    YOUR CODE HERE    ####
