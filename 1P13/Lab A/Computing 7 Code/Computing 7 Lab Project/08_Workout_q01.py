""" ENG 1P13. Computing 7 Lab, Exercise 1.

Write a program that asks the user if they want a random number, then if 
they say that they do, displays a random number from 1 to 100. Repeat this 
until they say no. But try to make your program flexible – it should be 
case insensitive and should just use the first character (“y” or “n”) to 
decide what the user wants.

McMaster, 2024"""

import random

user = input("you want a random number? Enter y or n: ")
while user[0].lower() != "n":
    print(random.randint(1, 100))
    user = input("you want a random number? Enter y or n: ")