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

# Remove comment to run each line

#t.circle(5)

#t.circle(5,10)

#t.dot()

#t.clear()

#t.stamp()

#t.write("my favourite IAI is:")

#t.write("my favourite IAI is:", align="center")

#t.write ("my favourite IAI is:", font= ("arial", 20, "normal"))
# ------------------
# End of your code

# Make a clean exit
screen.exitonclick() 
turtle.done()
