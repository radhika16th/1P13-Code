""" 
ENG 1P13. Computing 1 Lab, Activity 2.

Import and explore the math module.

Use math.<tab> in Spyder to find a function you don’t recognize and use help() 
to figure out what it does. Try writing some code to implement the new function

McMaster, 2024"""


####    YOUR CODE HERE    ####
import math

help(math)
print(round(math.degrees(math.pi/3)))

print(int(82.9))
print(math.trunc(82.9))
print(math.floor(82.9))
print(round(82.9))

print(math.isinf(5))