""" 
ENG 1P13. Computing 8 Lab, Pre-Lab Debrief Exercise 3.

Write a pure function sumColumn(a, col) that returns the sum of elements 
in column col of the rectangular (non-ragged) two-dimensional list a.

McMaster, 2024"""


def sumColumn(a, col):
    total = 0
    
    for r in a:
        total += r[col]
    return total