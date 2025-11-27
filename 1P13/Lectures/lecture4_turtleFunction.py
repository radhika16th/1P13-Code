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
a = screen.numinput("Config", "Enter number of sides: ")
b = screen.numinput("Config", "Enter the side length: ")
c = screen.numinput("Config", "How many times do you wanna repeat it: ")

def draw_poly(a, b, c):
    for a in range(c):
        for i in range(a):
            t.forward(b)
            t.right(360/a)
    
draw_poly(int(a), int(b), int(c))

# ------------------
# End of your code

# Make a clean exit
screen.exitonclick()
turtle.done()
