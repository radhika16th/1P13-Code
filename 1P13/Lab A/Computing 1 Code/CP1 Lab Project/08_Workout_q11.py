""" 
ENG 1P13. Computing 1 Lab, Workout Exercise 11.

Write a program that gets the constants a, b, and c from the user and then 
computes and displays the two solutions to the quadratic formula, as shown 
below. 

x=(-b±√(b^2-4ac))/2a

McMaster, 2024"""

####    YOUR CODE HERE    ####
import math

a = int(input("enter a-val: "))
b = int(input("enter b-val: "))
c = int(input("enter c-val: "))

if ((b**2 - 4*a*c) < 0):
    print("there aren't any sols")
else:
    x = ((b*-1) + math.sqrt(b**2 - 4*a*c))/2*a
    xTwo = ((b*-1) - math.sqrt(b**2-4*a*c))/2*a
    
    print(f"The x-vals are: {x} and {xTwo}")