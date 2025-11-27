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

# ------------------
# End of your code

# Make a clean exit
screen.exitonclick() 
turtle.done()
