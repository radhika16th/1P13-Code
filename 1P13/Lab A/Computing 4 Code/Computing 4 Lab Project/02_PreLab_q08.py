""" 
ENG 1P13. Computing 4 Lab, Pre-Lab Debrief Exercise 8.

Write a function that accepts three numbers as parameters, then uses nested 
if statements to return 1, 2, or 3 depending on which of the numbers was the 
highest. Don’t use and, or, or not for this.

McMaster, 2024"""

def highNum(a, b, c):
    """Determine the highest number between 3 inputs, and returns 1, 2, 
    or 3, indicating the highest number"""
    if a > b:
        if a > c:
            return 1
        else:
            return 3
    elif b > c:
        return 2
    else:
        return 3
    
print(highNum(310000, 4000297, 5222))