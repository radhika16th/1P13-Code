""" 
ENG 1P13. Computing 8 Lab, Pre-Lab Debrief Exercise 10.

The code below is intended to implement a tic tac toe board and then place 
an X in the middle square, but it’s not working right. 

Explain in your own words what is going wrong and why this code behaves the 
way it does. Include a diagram of the situation (see textbook section 10.13).

Now replace the second line above with code that will create a square board 
using the size variable, but this time placing the X will work properly.

McMaster, 2024"""

'''
## Original code

size = 3
tictactoe = [[""] * size] * size 
tictactoe[1][1] = "X" 
print(board)
'''

size = 3
#tictactoe = [[""] * size] * size 

tictactoe = []
for i in range(size):
    r = [""] * size
    tictactoe.append(r)

tictactoe[1][1] = "X" # references the same list in the first bracket, that's why it's printed 3 times.
print(tictactoe)