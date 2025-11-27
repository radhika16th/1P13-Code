""" 
ENG 1P13. Computing 10 Lab, Workout Exercise 3 Solution.

Write a function called average(num_list) that returned the average numeric 
value found in a list. Use exception handling to ignore any values in the 
list that are not numeric, returning the average of only the numeric values 
in the list. Return 0 if an average cannot be computed from the list because 
there are no non-numeric values.

McMaster, 2024"""

"""def average(num_list):
    sumN = 0
    countNon = 0
    
    for num in num_list:
        if type(num) == int:
            sumN += num
        else:
            countNon += 1
            
    if countNon == len(num_list):
        return 0
    else:
        return sumN / (len(num_list) - countNon)"""
    
def average(num_list):
    sumN = 0
    count = 0
    
    try:
        for num in num_list:
            try:
                sumN += num
                count += 1
            except TypeError:
                pass
            
            return sumN / count
    except ZeroDivisionError:
            return 0
    except TypeError:
        return 0
    
num_list = ["0", "j"]
print(average(num_list))