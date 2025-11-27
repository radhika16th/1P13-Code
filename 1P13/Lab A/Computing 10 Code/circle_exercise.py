"""
Exercise 1: Make the instance variables private. Make
color into a read-only attribute, allow read and write
access to the radius, but raise an exception if someone
tries to set a 0 or negative radius. When you're
finished the test code should output exactly the same
text. Test your changes fully.

Exercise 2: Write an is_in_circle method that will
return True if a given point is inside the circle, False
otherwise. It should call on a private method that
returns the Euclidean distance from the center to a
given point. Test the new methods fully.

Exercise 3: Modify the Circle class so that the
get_circumference operation is faster. Make sure you
don't increase the amount of memory required by Circle
objects. When you're finished the test code should
output exactly the same text. Make sure you fully test
all your changes.

Sam Scott, McMaster University, 2024"""
import math

class Circle:
    """ This class defines circle objects """

    def __init__(self, radius, color, x, y):
        """ Initializer function, sets initial radius,
        color, and the location of the center of the
        circle (x, y)"""
        self.__circumference = math.pi*radius*2
        self.__color = color
        self.__x, self.__y = x, y

    def get_radius(self):
        """ Returns the radius of this circle """
        return self.__circumference/(2*math.pi)

    def set_radius(self, radius):
        """ Sets the radius of this circle """
        if radius <= 0:
            raise ValueError("radius can't be negative or zero.")
        self.__circumference = math.pi*radius*2

    def __distance(self, x, y):
        return((self.__x - x)**2 + (self.__y - y)**2) ** 0.5

    def is_in_circle(self, x, y):
        return self.__distance(x,y) <= self.__circumference

    def get_position(self):
        """ Returns the position as [x, y] """
        return [self.__x, self.__y]

    def get_color(self):
        return self.__color

    def move(self, dx, dy):
        """ Moves the circle. Movement distance is given by dx and dy."""
        self.__x += dx
        self.__y += dy

    def get_circumference(self):
        """ Computes and returns the circumference of the circle """
        return self.__circumference

    def __str__(self):
        return f"Circle ({self.__color}) at ({self.__x},{self.__y}) with radius {self.get_radius}"

# --------------------------
# Test code - do not change!
# --------------------------
c = Circle(7.2, "red", 0, 0)
print("circle:", c)
print("circumference:", c.get_circumference())
print(c.get_color())
print()

c.set_radius(10)
print("circle:", c)
print("(radius has changed to",c.get_radius(),")")
print("new circumference:", c.get_circumference())
print()

print(c.is_in_circle(9, 9))
print(c.is_in_circle(5, 5))