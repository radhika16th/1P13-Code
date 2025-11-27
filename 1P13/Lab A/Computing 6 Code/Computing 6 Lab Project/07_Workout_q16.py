""" 
ENG 1P13. Computing 6 Lab, Workout Exercise 16.

Write a program to create a CSV file with a name chosen by the user. 
Write 100 integers created randomly into the file using text I/O. 
Integers are separated by commas in the file. Read the data back from 
the file and display the data in increasing order.

McMaster, 2024"""

import random

user = str(input("Enter file name: "))

f = user + ".txt"
file = open(f, "w")

for i in range(1, 100):
    file.write(str(random.randint(1, 100)) + ", ")
file.write(str(random.randint(1, 100)))

file.close()

# read back stuff
file = open(f)

for line in file:
    x = line.split(", ")
    
    nums = []
    for a in x:
        nums.append(int(a))
        
file.close()

print(nums)

nums.sort()
print(nums)