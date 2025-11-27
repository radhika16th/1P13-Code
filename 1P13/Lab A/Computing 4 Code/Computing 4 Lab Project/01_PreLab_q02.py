""" 
ENG 1P13. Computing 4 Lab, Pre-Lab Debrief Exercise 2.

Write a function is_rightangled which, given the length of three sides of a 
triangle, will determine whether the triangle is right-angled. Assume that 
the third argument to the function is always the longest side. It will return 
True if the triangle is right-angled, or False otherwise. (Remember the 
floating-point precision issue!)


McMaster, 2024"""


def is_rightangled(a, b, c):
    """This determies where a triangle with the given a, b, c contains a right 
    angle, returning true or false."""
    return round(a**2 + b**2, 6) == round(c**2, 6)

print(is_rightangled(3, 4, 5))