""" ENG 1P13. Computing 7 Lab, Exercise 11.

Write a function that returns a hyphenated version of a string by replacing 
all whitespace characters (spaces, carriage returns, and tabs) with the dash 
character "–". For an extra challenge, make sure that each sequence of 
whitespace characters is only replaced with one dash character. 

McMaster, 2024"""

def replace(sen):
    new_s = ""
    
    for i in sen:
        if i.isspace():
            new_s += "-"
        else:
            new_s += i
            
    return new_s

sen = "\tere\r wer   sdefsef"
print(replace(sen))