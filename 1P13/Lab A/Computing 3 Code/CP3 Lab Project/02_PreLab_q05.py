""" 
ENG 1P13. Computing 3 Lab, Pre-Lab Debrief Exercise 5.

Write a function roll_dice_set(n, sides) that returns the result of rolling n 
dice with the given number of sides. Call roll_one_die repeatedly to make this 
happen (using the accumulator pattern). Give the parameters default values so 
that the default roll is two six-sided dice.

McMaster, 2024"""

import random

def roll_one_die(sides):
    return random.randint(1, sides)

def roll_dice_set(n, sides):
    total = 0
    for i in range(n):
        total += roll_one_die(sides)
    return total

print(roll_dice_set(2, 6))