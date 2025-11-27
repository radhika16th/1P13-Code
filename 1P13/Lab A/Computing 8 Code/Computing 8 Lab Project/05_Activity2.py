""" 
ENG 1P13. Computing 8 Lab, Activity.

Write a function best_average(grades) that accepts a 2D list, where each 
row contains a list of grades from a course. Return the index value of the 
list with the highest average.

McMaster, 2024"""

course_grade_data = [ [55,96,56,79,45,67,46,68],
                      [99,23,56,98,56,78,97,87,55],
                      [12,55,88,46,87,76,87] ]

def best_average(grades):
    for i in grades:
        best = 0
        index_Val = 0
        
        for n in range(len(i)):
            if i[n] > best:
                best = i[n]
                index_Val = n
        
        print(best, f"At index, {index_Val}")
        
def easier_best_average(grades):
    for i in grades:
        print(max(i))
    
best_average(course_grade_data)
print()
easier_best_average(course_grade_data)