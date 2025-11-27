""" 
ENG 1P13. Computing 8 Lab, Demo 1.

    Considering the provided list below:
        What is math_grades[2]?
        What is math_grades[1][0]?
        
McMaster, 2024"""

math_grades=[["Alex", 90], 
             ["Hiba", 89], 
             ["Lynn", 95], 
             ["Max", 75], 
             ["Sam", 85]]

print(math_grades[2])

for grade in math_grades:
    if grade[0] == "Lynn":
        print(grade[1])
        
print(math_grades[1][0])

for grade in math_grades:
    if grade[0] == "Hiba":
        print(grade[1])