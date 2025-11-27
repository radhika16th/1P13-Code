""" 
ENG 1P13. Computing 10 Lab, Pre-Lab Debrief Exercise 6 Solution.

Create a UML class diagram for a class to simulate a “measuring scale” 
guessing game. The game is played by creating a Scale object in the 
shell and calling its public methods. Make sure to mark which methods 
are public (+) or private (-). 

Here are some specifications: 
    - When a Scale object is created (__init__ method), it has a random 
integer weight from 1 to 100 grams on the left side, and 0 on the 
right side 
    - The user can use public methods to add or remove weight from the 
    right side of the scale in int quantities. The right-side can’t go 
    below 0 grams. 
    - The user can use public methods to find out if the scale is balanced 
    or if the right side is too heavy or too light and how much weight is 
    on the right-hand side 
    - When printed (__str__ method), a Scale object shows the amount of 
    weight on the right, and reports whether it is too much, too little, 
    or just right. 

Implement the class below. Use the techniques of information hiding and 
check method parameters so that it is difficult for the user to “cheat” or 
put the scale into a bad state. Raise exceptions as necessary.

McMaster, 2024"""

import random

class Scale:
    def __init__(self):
        self._left_weight = random.randint(1, 100)
        self._right_weight = 0

    def add_weight(self, weight):
        if weight <= 0:
            raise ValueError("the weight added must be a positive integer.")
        self._right_weight += weight

    def remove_weight(self, weight):
        if weight <= 0:
            raise ValueError("the weight removed must be a positive integer.")
        if weight > self._right_weight:
            raise Exception("you can't remove more weight than what is currently on the right side.")
        self._right_weight -= weight

    def is_balanced(self):
        if self._right_weight == self._left_weight:
            return "balanced"
        elif self._right_weight < self._left_weight:
            return "too light"
        else:
            return "too heavy"

    def get_right_weight(self):
        return self._right_weight

    def __str__(self):
        return f"The right side weight is {self._right_weight} grams. Currently it is {self.is_balanced()}."

if __name__ == "__main__":
    scale = Scale()
    print(scale)
    scale.add_weight(100)
    print(scale) 
    scale.remove_weight(50)
    print(scale)