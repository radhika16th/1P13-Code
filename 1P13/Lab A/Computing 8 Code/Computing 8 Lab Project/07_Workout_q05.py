""" 
ENG 1P13. Computing 8 Lab, Workout Exercise 5.

Write a modifier function clean2D(a) that searches through a two-dimensional 
list of data a and “cleans” it. 
    - Round all numeric values to the nearest integer. 
    - Replace negative values and missing values (represented by special value None) with 0 
    - Replace values > 100 with 100 
test_data = [[113.5, 2, 1, -6, None], [None, 12.2, -5, 1, None, None]]


McMaster, 2024"""

test_data = [[113.5, 2, 1, -6, None], [None, 12.2, -5, 1, None, None]]

def clean2D(a):
    for l in a:  
        for i in range(len(l)):
            if l[i] == None or l[i] < 0:
                l[i] = 0
            if l[i] > 100:
                l[i] = 100
            l[i] = int(l[i])
        
    return a

print(clean2D(test_data))