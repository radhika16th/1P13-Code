""" A turtle graphics example that demonstrates some of the basics.

Sam Scott, McMaster, 2024"""

# Import the turtle module
import turtle

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Hello, Turtle!"

# Set up the screen
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# More Screen Setup
screen.bgcolor(0.3, 0.9, 0)

# Create the turtle object
t = turtle.Turtle()

# Start of your code
# ------------------
t.shape("turtle")

# Get Some Input
x = screen.numinput("Starting Coordinates","X")
y = screen.numinput("Starting Coordinates","Y")
color = screen.textinput("Square Color","What's your favorite color?")

# get to the start position
t.up()
t.goto(x, y)
t.down()
t.fillcolor(color)

# draw the square
t.begin_fill()
t.forward(100)
t.right(90)
t.forward(100)
t.right(90)
t.forward(100)
t.right(90)
t.forward(100)
t.end_fill()

# put some text
t.up()
t.forward(10)
t.right(90)
t.forward(50)
t.write("Here's your "+color+" square!", align="center", font=("courier",20,"bold"))

# get out of the way!
t.hideturtle()

# ------------------
# End of your code

# Call this at the end
screen.exitonclick()
turtle.done()
