""" ENG 1P13. Computing 7 Lab, Demo 4.

String processing: Analysis

McMaster, 2024"""

def count_whitespaces(sen):
    count = 0
    
    for c in sen:
        if c == " ":
            count += 1
            
    return count

sen = "Hello my name is  ..."
print(count_whitespaces(sen))