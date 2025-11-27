""" 
ENG 1P13. Computing 6 Lab, Pre-Lab Debrief Exercise 13.

Write a function curve(grades) that takes a list of student grades from 
0 to 100, and assigns letter grades based on the following scheme:

    Find the best grade in the original list of grades
    For each grade in grades
        Assign A if grade is >= best - 10
        Assign B if grade is >= best - 20
        Assign C if grade is >= best - 30
        Assign D if grade is >= best - 40
        Assign F otherwise.
        
Return a list of letter grades that corresponds to the initial list of grades.
(In case this makes you nervous, don’t worry, we would never assign grades in this way!)

McMaster, 2024"""

def highestGrade(grades):
    #best = max(grades)
    best = 0    
    for i in range(1, len(grades)):
        if grades[i] > grades[i-1] and best < grades[i]:
            best = grades[i]
    
    return best

def curves(grades):
    letterGrade = [0] * len(grades)
    best = highestGrade(grades)
    
    for i in range(len(grades)):
        if grades[i] >= best - 10:
            letterGrade[i] = 'A'
        elif grades[i] >= best - 20:
            letterGrade[i] = 'B'
        elif grades[i] >= best - 30:
            letterGrade[i] = 'C'
        elif grades[i] >= best - 40:
            letterGrade[i] = 'D'
        else:
            letterGrade[i] = 'F'
            
    return letterGrade

print(curves([0, 90, 80, 70, 60, 50, 100, 89, 45, 73, 87, 11]))