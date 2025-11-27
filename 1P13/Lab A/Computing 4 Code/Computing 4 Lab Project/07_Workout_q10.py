""" 
ENG 1P13. Computing 4 Lab, Workout Exercise 10.

Canada Post calculates the cost (in dollars) of shipping based on the 
weight of the package (in kilograms). If the weight is 1 kg or less, the 
flat rate of $5 applies. If it’s more than 1 kg but still 5 kg or less, 
there’s a flat rate of $10. Otherwise, it’s $2 per kg, unless the package 
weighs more than 50 kg. Then it cannot be shipped. Write a function that 
gets a weight parameter and uses a chained if statement to return the cost 
of shipping or False if the item cannot be shipped.


McMaster, 2024"""

def costCalc(weight):
    """Determine the shipping cost in dollars associated with a package of a 
    gievn weight in kilograms"""
    if weight > 50:
        return False
    elif weight <= 1:
        return 5
    elif weight <= 5:
        return 10
    else:
        return 2 * weight

print(costCalc(1))
print(costCalc(2))
print(costCalc(10))
print(costCalc(90))