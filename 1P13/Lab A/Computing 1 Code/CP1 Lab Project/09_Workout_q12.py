""" 
ENG 1P13. Computing 1 Lab, Workout Exercise 12.

Write a “wedding planner” program that asks for the last names of each member 
of the happy couple, the wedding year, and number of guests. Then create a 
wedding ID consisting of the two last names and the year separated by a dash 
character (e.g., “Smith-Wesson-1852”) and compute the number of tables 
required for the wedding. Assume 10 people to a table. Then output the 
wedding ID and the number of guests. (The rounding part is a bit tricky…)

Below is an example of how the project should run:
    
    Enter the last names of the two people getting married.
    Smith 
    Patel
    What is the year of the wedding? 2025
    How many guests are expected? 101

    Wedding ID Smith-Patel-2025 requires 11 tables.

McMaster, 2024"""

####    YOUR CODE HERE    ####
import math

p1 = input("Enter last name of partner: ")
p2 = input("Enter last name of partner: ")
year = input("Enter the year: ")
numOfGuests = int(input("Enter guests: "))

print(f"Wedding ID {p1}-{p2}-{year} requires {round(numOfGuests//10)+1} tables")

