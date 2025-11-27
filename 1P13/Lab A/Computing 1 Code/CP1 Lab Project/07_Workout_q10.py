""" 
ENG 1P13. Computing 1 Lab, Workout Exercise 10.

Write a program that reads an integer between 0 and 999 and adds all the 
digits in the integer. For example, if an integer is 932, the sum of all 
its digits is 14. (You can use // and % for this.)

McMaster, 2024"""

####    YOUR CODE HERE    ####
num = int(input("Enter your num: "))
add = 0

while num != 0:
    add += (num % 10)
    num = num // 10
    
print(add)