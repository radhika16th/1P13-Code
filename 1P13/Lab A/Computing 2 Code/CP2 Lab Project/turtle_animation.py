""" Animation

Draw the background with one turtle.
Then animate with a second turtle.
    - draw, update screen, wait, repeat

Warning
- The more shapes on the screen, the slower the animation

Sam Scott, McMaster, 2024"""

# Import the turtle module
import turtle
import time
import random

# Constants (you can change these)
SCREEN_WIDTH = 450
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Animation Example"

# Set up the screen
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)
screen.addshape("bird.gif") # load the image
screen.tracer(0) # turn off turtle animations and updates

# turtle for background graphics
bg = turtle.Turtle() # to draw the background
bg.hideturtle()
for pos in range(10): # draws some random shapes
    bg.up()
    bg.goto(random.randint(-SCREEN_HEIGHT, SCREEN_HEIGHT//2), random.randint(-SCREEN_HEIGHT//2, SCREEN_HEIGHT//2))
    bg.fillcolor(random.random(), random.random(), random.random())
    size = random.randint(300, 500)
    bg.down()
    bg.begin_fill()
    for _ in range(4):
        bg.fd(size)
        bg.right(90)
    bg.end_fill()
screen.update() # show the shapes we drew

# turtle for animation
t = turtle.Turtle()
t.hideturtle()
t.up()
t.pencolor("darkblue")

for x in range(-SCREEN_WIDTH, SCREEN_WIDTH, 5):
    t.clear()
    t.up()
    t.goto(x, 0)
    t.dot(40)
    screen.update()
    time.sleep(1/60)

# Call this at the end
screen.exitonclick()
turtle.done()
