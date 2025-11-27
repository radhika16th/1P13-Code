"""
ENG 1P13. Computing 6 Lab, Activity 2.

Write a program that reads digits.txt in the folder for this week’s code.

There are 1797 lines, each containing 64 integers, for a total of 115,008
integers.

Create a list containing the average integer value of each row, then compute
the overall average.

    Read each line and split it to create a list.
    Compute the average value of each list (use sum and len for this).
    Append the average value to a list of averages.
    Print the list of averages
    Compute and print the average value of the list of averages.

McMaster, 2024"""

####    YOUR CODE HERE    ####
file = open("digits.txt")
avgs = []

for line in file:
    x = line.split(" ")

    print(x)
    sumX = 0
    for i in x:
        if i != "\n":
            sumX += int(i)
        
    avgs.append(sumX/64)
    
file.close()

print(avgs)
print(sum(avgs)/len(avgs))