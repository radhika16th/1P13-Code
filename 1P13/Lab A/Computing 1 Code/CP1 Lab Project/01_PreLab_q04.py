""" 
ENG 1P13. Computing 1 Lab, Pre-Lab Debrief Exercise 4.

Write a program that computes and displays a student’s mark in a computer 
programming course from their five assignment grades, their midterm grade, 
and their final exam grade (assume the weightings are 30, 30, and 40 
respectively). The program should get the name of the student and the marks 
out of 100, then perform the necessary calculations and output the final 
grade, rounded to 1 decimal place. 


McMaster, 2024"""


name = str(input("Enter your name: "))

assignMarks = 0
for i in range(5):
    grade = float(input(f"Enter your assignment {i+1} grade: "))
    assignMarks += grade

midMarks = int(input("Enter your midterm grade: "))

finalMarks = int(input("Enter your final grade: "))

assignMarks = (assignMarks / 5) * 0.3
midMarks *= 0.3
finalMarks *= 0.4

print(f"{name}, your final grade is {(assignMarks + midMarks + finalMarks):.1f}")
