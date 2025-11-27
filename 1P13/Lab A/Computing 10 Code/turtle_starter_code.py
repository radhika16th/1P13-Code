""" An example of a function that raises exceptions.

If your program crashes, you might not be able to close the turtle window. 
Type turtle.done() in the console, then you can close it.

Exercise - catch any exception from the drawTriangle method and display
the message to the user, then exit.

Sam Scott, McMaster, 2024"""

# Import the turtle module
import turtle

# Constants (you can change these)
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 400
WINDOW_TITLE = "Isoceles Triangles"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)
# Create the turtle object
t = turtle.Turtle()

# Start of your code
# ------------------
def drawTriangle(t, leg_length, vertex_angle):
    """Draw an isoceles triangle based on the leg length and vertex angle
    given. Raises exceptions on bad values."""
    import math
    if type(t) != turtle.Turtle:
        raise TypeError("t is not a Turtle.")
    if leg_length <= 0:
        raise ValueError("leg_length must be a positive number")
    if vertex_angle <=0 or vertex_angle >= 180:
        raise ValueError("vertex angle must be between 0 and 180")
    
    base_angle = (180-vertex_angle)/2
    # Use cosine law for length of 
    base_length = math.sqrt(2*leg_length**2 * (1-math.cos(math.radians(vertex_angle))))
    
    t.down()
    t.pensize(3)
    t.forward(leg)
    t.back(leg)
    t.right(vertex_angle)
    t.forward(leg)
    t.left(180-base_angle)
    t.forward(base_length)

# Main program 
t.up()
t.goto(-150,0)
t.left(90)

leg = screen.numinput("Triangle Config", "Length of Isoceles Triangle's Legs")
vertex = screen.numinput("Triangle Config", "Size of Vertex Angle")
drawTriangle(t, leg, vertex)    
# ------------------
# End of your code

# Make a clean exit
screen.exitonclick()
turtle.done()

