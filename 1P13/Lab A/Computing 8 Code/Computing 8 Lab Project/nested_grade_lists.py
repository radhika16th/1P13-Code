"""
Starter Code for Nested Grade List Exercise.

Sam Scott, McMaster University, 2024
"""

course_grade_data = [[55,96,56,79,45,67,46,68],
                     [99,23,56,98,56,78,97,87],
                     [12,55,88,46,87,76,87,88] ]

def grade_bump(grades, bump):  # add bump to every cell
    for r in grades:
        for c in range(len(r)):
            r[c] += bump
            
    return grades

print(course_grade_data, "\n")

grade_bump(course_grade_data, 5)

print(course_grade_data)
