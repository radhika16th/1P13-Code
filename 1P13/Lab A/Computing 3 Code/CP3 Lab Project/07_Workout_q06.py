""" 
ENG 1P13. Computing 3 Lab, Workout Exercise 6.

Write a function average(num_list) that accepts a list of numbers as a 
parameter and returns the average of the numbers in the list (using the 
accumulator pattern).

McMaster, 2024"""

num_list = []
numOfNums = int(input("enter number of numbers that will be entered: "))
for i in range(numOfNums):
    n = int(input("enter num: "))
    num_list.append(n)

def average(num_list):
    sum = 0
    for n in num_list:
        sum += n
    return sum / len(num_list)

print(average(num_list))