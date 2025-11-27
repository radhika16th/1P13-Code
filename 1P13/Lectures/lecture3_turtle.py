""" Use this as a template for your turtle programs.

TIP: In Spyder, go to Tools-->Preferences-->Run, and choose
     "Remove All Variables before Execution"

TIP: If your program crashes, you might not be able to close the window. 
     Type turtle.done() in the console, then you can close it.

Sam Scott, McMaster, 2024"""


# Import the turtle module
import turtle

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "My First Turtle Program"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle object
t = turtle.Turtle()

# Start of your code
# ------------------
t.speed(10) # change of speed
t.shape("turtle") # change of shape
t.stamp() # stamp the image onto the canvas
t.forward(100) # moves forward, right, left, back
t.right(90)

t.pencolor("darkred") # change of colour
t.width(5) # default width is 1

t.forward(50)
t.left(135)
t.back(100)

t.up() # lift pen up
t.goto(-200, 50)
t.down() # put pen down

t.stamp()
t.begin_fill() # fill the shape, default colour: black
t.fillcolor("goldenrod") # change defauly colour to golden
t.forward(90)
t.left(90)
t.forward(90)
t.left(90)
t.forward(90)
t.left(90)
t.forward(90)
t.left(90)
t.end_fill() # stop filling

t.hideturtle() # hide the turtle

# End of your code

# Make a clean exit
screen.exitonclick() 
turtle.done()
