""" 
ENG 1P13. Computing 1 Lab, Pre-Lab Debrief Exercise 9.

Take a look at the provided code, which can be found as the what_is_wrong.py 
program on Avenue. 

This program is broken. It's supposed to take an integer percentage
from the user that represents how much of a pie they want. Then it outputs
the correct angle to cut as an integer, rounded down.

For example if the user wants 23% of the pie, the angle should be 82
(82.8 rounded down is 82).

With a partner (if possible) discuss what is wrong and think of as many ways 
as you can to fix it. Then implement your preferred solution. 


McMaster, 2024"""


####    ADD YOUR CODE TO THE PROGRAM BELOW TO FIX THE BUG    ####

#### Input
print("I have a delicious pie. What percentage of the pie do you want? ")

#### Processing
percentOfPie = int(input())
areaOfPie = (percentOfPie / 100) * 360

#### Output
print("Your piece will have an arc angle of about", int(areaOfPie), "degrees")

"""
you can also:
    - import math, and do math.floor()
    - (percentOfPie * 360) // 100

if you do round(), it will round up.
"""
