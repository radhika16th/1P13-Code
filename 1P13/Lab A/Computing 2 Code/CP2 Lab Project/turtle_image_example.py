""" Image stamping.

This only works with gifs, animated gifs are not animated
on the canvas, and the gifs cannot be rotated.

Sam Scott, McMaster, 2024"""

# Import the turtle module
import turtle

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Image Example"

# Set up the screen
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT) 
screen = turtle.Screen()
screen.title(WINDOW_TITLE) 
screen.addshape("bird.gif") # load the image

# Your Code Goes Here
t = turtle.Turtle() 
t.shape("bird.gif") # set the turtle to show the image
t.up()
for x in range(-SCREEN_WIDTH//2, SCREEN_WIDTH//2, 200):
    t.goto(x, 0)
    t.left(90)
    t.stamp()  # stamp the image onto the canvas
t.shape("classic")

# Call this at the end
screen.exitonclick()
turtle.done()
