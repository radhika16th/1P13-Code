""" An example of importing the Circle class
and then creating and drawing a circle.

Sam Scott, McMaster, 2024"""

# Import the turtle module
import turtle
import circle

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Circles!"

# Set up the screen
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create a turtle and mark the center
t = turtle.Turtle()
t.speed(9)

# create and draw a circle
c = circle.Circle(50, "brown", 300, 0)
c.draw(t)

# create and draw a target
target1 = circle.Circle(20, "red", 0, 0)
target2 = circle.Circle(40, "blue", 0, 0)
target3 = circle.Circle(60, "black", 0, 0)
target1.draw(t)
target2.draw(t)
target3.draw(t)

# Make a clean exit
screen.exitonclick()
turtle.done()