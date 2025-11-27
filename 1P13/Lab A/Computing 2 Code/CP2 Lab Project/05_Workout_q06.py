""" 
ENG 1P13. Computing 2 Lab, Workout Exercise 6.

Write a program that asks the user for a scale factor (pixels per unit) 
and then draws a pair of axes on the screen showing the scale of each 
axis (according to the user’s preference). Then draw a sine and cosine 
wave in different colors along and the average y coordinate plotted for 
each function.


McMaster, 2024"""

# change the ticks to match the curve

####    YOUR CODE HERE    ####
import turtle
import math

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Graphs!"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle object
t = turtle.Turtle()

# variable
scale = screen.numinput("scale", "Enter the scale: ")

# x-axis
t.penup()
t.goto(0, SCREEN_HEIGHT/2)
t.pendown()
t.right(90)
t.forward(SCREEN_HEIGHT)

# y-axis
t.penup()
t.goto(-SCREEN_WIDTH/2, 0)
t.pendown()
t.left(90)
t.forward(SCREEN_WIDTH)


# x-axis ticks - positive direction
for i in range(1, 4):
    t.penup()
    t.goto(0, 0)
    t.left(90)
    t.forward(i*scale)
    t.pendown()
    t.right(90)
    t.forward(5)
    t.back(10)
    t.forward(5)
    
# x-axis ticks - negative direction
for i in range(1, 4):
    t.penup()
    t.goto(0, 0)
    t.right(90)
    t.forward(i*scale)
    t.pendown()
    t.left(90)
    t.forward(5)
    t.back(10)
    t.forward(5)
    
# y-axis ticks - positive direction
for i in range(1, 9):
    t.penup()
    t.goto(0, 0)
    t.forward(i*scale)
    t.pendown()
    t.left(90)
    t.forward(5)
    t.back(10)
    t.forward(5)
    t.right(90)

# y-axis ticks - negative direction
for i in range(1, 9):
    t.penup()
    t.goto(0, 0)
    t.backward(i*scale)
    t.pendown()
    t.left(90)
    t.forward(5)
    t.back(10)
    t.forward(5)
    t.right(90)

# sin curve
t.penup()
t.goto(-SCREEN_HEIGHT, 0)
t.pendown()
t.pencolor("pink")

for x in range(-SCREEN_HEIGHT, SCREEN_HEIGHT):
    y = scale * math.sin(x / scale)
    t.goto(x, y)

# cosine curve
t.penup()
t.goto(-SCREEN_HEIGHT, 0)
t.pendown()
t.pencolor("blue")

for x in range(-SCREEN_HEIGHT, SCREEN_HEIGHT):
    y = scale * math.cos(x / scale)
    t.goto(x, y)
    
t.hideturtle()
screen.exitonclick() 
turtle.done()