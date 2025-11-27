# Import the turtle module
import turtle
import random

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "User Inputs!"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle object
t = turtle.Turtle()

# Start of your code

screen.tracer(0) # to get the drawing to be on quickly

x = screen.numinput("Config", "x-val: ")
y = screen.numinput("Config", "y-val: ")

t.up()
t.goto(x, y)
t.down()
t.width(5)

t.pencolor(random.random(), random.random(), random.random()) # rbg

for _ in range(5):
    t.forward(50)
    t.left(360/5)
    
screen.update() # update the screen with the drawing
# End of your code

# Make a clean exit
screen.exitonclick() 
turtle.done()