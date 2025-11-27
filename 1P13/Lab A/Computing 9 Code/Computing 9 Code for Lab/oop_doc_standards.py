"""This file describes object-oriented programming documentation standards 
for ENG 1P13.

Every python file should start with a docstring header like this one. It
should contain your name, student number, and a short description of the
purpose of the program.

Sam Scott, McMaster, 2024"""

class MyClassName():    # Class names start with a Capital letter
    """Classes should gave a docstring that describes what they are for"""
    
    def moveTo(self, new_x, new_y):
        """A method should have a docstring like a regular function. It should
        describe what the parameters are for, what the return value is, and
        what the function outputs if anything. No need to describe the self
        parameter."""
    
    def doTheThing(self, x, y, Zebra):
        """Methods should have meaningful names, like get_mean.
        Parameters and variables should also have meaningful names like
        mean_population and user_age. Methods and parameter names should
        also start with lowercase letters. Function headers like the one on
        this function are not acceptable"""