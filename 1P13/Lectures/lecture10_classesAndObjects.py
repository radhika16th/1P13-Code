#%%
# var = Circle() --> address of the class
# type(var) --> Circle
# c.colour = "red" --> when called returns 'red'

# object is an instance of a class, instance (obj) can hold variables (FIELDS, instance variables)

import math

class Circle:
    def __init__(self, radius, color):
        self.radius = radius
        self.color = color
        self.x = 0
        self.y = 0
        
    def get_area(self):
        return math.pi * self.radius ** 2
    
    def get_radius(self):
        return self.radius
    
    def set_radius(self, radius):
        self.radius = radius
        
    def __str__(self):  # called whenever the object is casted as a string.
        return f"Circle: radius={self.radius}\n\t\tcolour={self.color}"
    
c = Circle(10, 'red')
c.set_radius(2)
print(c.get_radius())
print(c.get_area()) # i'm asking c what its area is
print(c)