"""
ENG 1P13. Computing 6 Lab, Activity 5.

Add to your code from the last activity so that it opens a new file named
“digit_averages.txt” and writes the average value of each row from “digits.txt”
into the new file, one per line.

McMaster, 2024"""

####    YOUR CODE HERE    ####
file = open("digits.txt")
avgs = []

for line in file:
    x = line.split(" ")

    sumX = 0
    for i in x:
        if i != "\n":
            sumX += int(i)
        
    avgs.append(sumX/64)
    
file.close()

file = open("digit_averages.txt", "w")

for a in avgs:
    file.write(str(a) + "\n")
    #file.write("\n")

file.close()