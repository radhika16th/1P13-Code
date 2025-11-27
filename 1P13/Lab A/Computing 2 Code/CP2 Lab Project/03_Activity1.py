""" 
ENG 1P13. Computing 2 Lab, Activity 1.

Use the accumulator pattern to complete the following summation: 

     10 
𝑓(𝑥)= ∑((𝑥^𝑛) + (5^𝑛))
     n=1

McMaster, 2024"""


####    YOUR CODE HERE    ####
sumX = 0
x = int(input("enter a num: "))

for i in range(1, 11):
    sumX += ((x**i)+(5**i))
    
print("sum =", sumX)