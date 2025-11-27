""" ENG 1P13. Computing 7 Lab, Activity 3.

Write a function that accepts a string as input and returns a new string 
that is a copy of the original but with the capitalization reversed.

reverse_capitals("Hi There!") -> "hI tHERE!"

McMaster, 2024"""

def reverse_capitals(s):
    new_s = ""
    for letter in s:
        if letter.isupper():
            new_s += letter.lower()
        elif letter.islower():
            new_s += letter.upper()
        else:
            new_s += letter
    
    return new_s

print(reverse_capitals("Hi There!"))

"""
def reverse_capitals(s):
    new_s = ""
    
    for c in s:
        if ord(c) > 64 and ord(c) < 92:
            new_s += c.lower()
        else:
            new_s += c.upper()
            
    return new_s

print(reverse_capitals("Hi There!"))
"""