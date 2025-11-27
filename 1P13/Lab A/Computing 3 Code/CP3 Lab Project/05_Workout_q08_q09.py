""" 
ENG 1P13. Computing 3 Lab, Workout Exercise 8 & 9.

Write a function accepts m as a parameter and returns the approximation of the 
geometric series using the first m terms:
 
    (1/2) + (1/4) + (1/8) + (1/16) + …

Then, write a function that returns nothing, but prints a table of 
approximations of the geometric series using 1 to p terms, where p is a 
parameter.

The table should follow this format:
p		 sum
----------------
1 		 0.5
2 		 0.75
3 		 0.875

McMaster, 2024"""

def geometric_series(m):
    total = 0
    for i in range(1, m+1):
        total += (1/2**i)
        print(i, "\t", total)
        
numInput = int(input("Enter the number, p: "))
print("p\tsum\n---------------------")
geometric_series(numInput)


