  """ 
ENG 1P13. Computing 5 Lab, Pre-Lab Debrief Exercise 5.

Write a program that plays a guessing game with the user. It 
should pick a random integer from 1 to 100, then allow the user 
to guess repeatedly until they get it right or until they’ve 
used 10 guesses. If their guess is wrong, output “higher” or 
“lower”. Once they get it right, congratulate them, report how 
many guesses they used and end the program. 

Going Further: If they enter an out-of-range guess, let them 
know and have them try again, without counting it against their
total number of guesses). The best practice here is to define a 
get_int(min, max) function that uses the input validation 
pattern to repeatedly prompt the user for an integer until they
enter a value in the range min to max. Then it returns the 
value they entered. You can call that function from the 
guessing game.


McMaster, 2024"""

import random

number = random.randint(1, 100)
print(number)

numGuess = 0
guess = 0

while numGuess < 10:
    guess = int(input("enter your guess: "))
    numGuess += 1
    
    if guess < 0 or guess > 100:
        print("invalid input. try again: ")
        guess = int(input("enter your guess: "))
    
    if guess > number:
        print("go lower")
    elif guess < number:
        print("go higher")
    else:
        print(f"you got it in {numGuess}!")
        break