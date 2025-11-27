""" 
ENG 1P13. Computing 1 Lab, Workout Exercise 3.

There are three variables: a, b, and c. Write code to rotate/shift the 
variables so that a's value is stored in b, b's value is stored in c, 
and c's value is stored in a.

The expected output after swapping is: 15 5 10


McMaster, 2024"""

a = 5
b = 10
c = 15

####    YOUR CODE HERE    ####
temp = a
a = c
c = b
b = temp


print(a, b, c)