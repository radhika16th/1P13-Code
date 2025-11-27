""" Example of a simple class to define a Circle object. Each Circle object
has 4 attributes (radius, color, x, and y) and 3 method (get_area, set_radius,
and move).

Sam Scott, McMaster University, 2024"""
import math

class Circle:
    """ This class defines circle objects """
    def __init__(self, radius, color, x, y):
        """ Initializer function, sets initial radius, color, and the location
            of the center of the circle (x, y)"""
        self.radius = radius
        self.color = color
        self.x = x
        self.y = y

    def get_area(self):
        """ Returns the area of this circle """
        return math.pi * self.radius**2

    def set_radius(self, radius):
        """ Sets the radius of this circle """
        self.radius = radius

    def move(self, dx, dy):
        """ Sets moves the circle. Movement distance is given by dx and dy."""
        self.x += dx
        self.y += dy

    def draw(self, t):
        """ Uses turtle t to draw itself. """
        t.up()
        t.goto(self.x, self.y-self.radius)
        t.setheading(0)
        t.down()
        t.color(self.color)
        t.width(5)
        t.circle(self.radius)
        t.up()
        t.goto(self.x, self.y)

    def __str__(self):
        return "Circle (" + str(self.color) + ") at (" + str(self.x) + "," + str(self.y) + ") with radius " + str(self.radius)

# The *Main* Code
# When this code is imported, the code below will not run.
# It will only run if this file is executed directly
if __name__ == "__main__":
    c = Circle(7.2, "red", 0, 0)
    d = Circle(3.5, "black", 10, 12)

    print("Initial Creation")
    print("c:",c,"@",id(c))
    print("d:",d,"@",id(d))
    print()

    c.move(5, -5)

    print("After calling c.move")
    print("c:",c,"@",id(c))
    print("d:",d,"@",id(d))
    print()

    c = d
    c.move(-10, -10)

    print("After c = d and c.move")
    print("c:",c,"@",id(c))
    print("d:",d,"@",id(d))
    print()
