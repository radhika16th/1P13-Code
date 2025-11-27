""" 
ENG 1P13. Computing 8 Lab, Activity 1.

Write a function name_counter(names, name) that accepts a list of names 
and a target name, and returns the number of occurrences of name in the 
2D list of names.

McMaster, 2024"""

course_list_data = [ ["John", "Raj", "Li", "Ann", "Bob", "Sara", "Rhea", "John"],
                     ["Ali", "Omar", "Ann", "Aileen", "Tony", "Zhang", "Liu"],
                     ["Ann", "Wang", "Mario", "Aileen", "Luigi", "Kelly", "Taj"]]

def name_counter(names, name):
    count = 0
    for n in names:
        for i in n:
            if str(i) == name:
                count += 1
    
    return count

print(name_counter(course_list_data, "Ann"))