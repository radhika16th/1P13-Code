""" 
ENG 1P13. Computing 2 Lab, Activity 2.

Recreate the PacMan drawing using the t.circle, t.dot, t.write methods, 
along with regular drawing methods (t.goto, t.forward, t.left, t.begin_fill, 
t.end_fill, t.up, t.down, etc.)


McMaster, 2024"""


####    YOUR CODE HERE    ####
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

t.fillcolor("black")
t.begin_fill()
t.left(30)
t.forward(100)
t.left(90)
t.circle(100, 300)
t.left(90)
t.forward(100)
t.end_fill()

t.penup()
t.goto(20, 50)
t.pendown()
t.dot(15, "white")

t.penup()
t.goto(-75, -150)
t.write("It's Pacman", align="center", font="arial")
t.hideturtle()