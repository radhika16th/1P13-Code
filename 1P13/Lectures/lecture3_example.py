# Import the turtle module
import turtle
import random

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Equilateral Triangles"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle object
t = turtle.Turtle()

# Start of your code
t.pencolor("Blue")
t.width(random.randint(1, 10))
x = random.randint(50, 300)
t.forward(x)
t.left(120)
t.forward(x)
t.left(120)
t.forward(x)
t.left(120)

t.up()
t.goto(-400, 50)
t.down()

t.width(random.randint(1, 10))
x = random.randint(50, 300)
t.forward(x)
t.left(120)
t.forward(x)
t.left(120)
t.forward(x)
t.left(120)

# End of your code

# Make a clean exit
screen.exitonclick() 
turtle.done()