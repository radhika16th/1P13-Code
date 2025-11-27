""" ENG 1P13. Computing 7 Lab, Activity 1.

Write a program that accepts two words as input and tells the user which 
word comes first lexicographically, or if they have entered the same word 
twice.

McMaster, 2024"""

x = input("enter a string: ")
y = input("enter a string: ")

if x > y:
    print(y, "comes first")
elif y > x:
    print(x, "comes first")
else:
    print("both are the same")