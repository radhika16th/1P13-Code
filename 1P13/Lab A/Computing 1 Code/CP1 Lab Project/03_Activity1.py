""" 
ENG 1P13. Computing 1 Lab, Activity 1.

Write code to produce the following common errors:
    SyntaxError
    IndentationError
    NameError
    TypeError
    ValueError


McMaster, 2024"""


####    YOUR CODE HERE    ####

#%% SyntaxError
print("i'm a syntax error");

#%% IndentationError
    print("i'm an indentation error")

#%% NameError
x = "i'm a name error"
print(X)

#%% TypeError
a = 2
print(a + "i'm a type error")

#%% ValueError
import math
print(math.sqrt(-1))