""" 
ENG 1P13. Computing 4 Lab, Workout Exercise 13.

Three criteria must be taken into account to identify leap years: 
    The year is evenly divisible by 4; 
    If the year can be evenly divided by 100, it is NOT a leap year, unless;  
    The year is also evenly divisible by 400. Then it is a leap year. 

Write a function that takes a year as a parameter and returns True if the year 
is a leap year, False otherwise. 

McMaster, 2024"""

def leap(year):
    """To determine if a given year is a leap year or not"""
    return (year%4 == 0 and year%100 != 0) or (year%100 == 0 and year%400 == 0)

print(leap(2024))
print(leap(2021))
print(leap(1908))
print(leap(1998))
print(leap(1900))
print(leap(2196))
print(leap(2194))