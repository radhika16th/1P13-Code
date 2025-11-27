""" 
ENG 1P13. Computing 8 Lab, Workout Exercise 13.

Write a “rescale” program for the digits.txt data. This is machine 
learning data in which each line of 64 numbers represents a compressed 
grayscale image of a digit. Your rescaling program should accept 
floating-point arguments representing the new minimum and maximum pixel 
values. Then it should read the file and create a digits_rescaled.txt 
file that is the result of linearly rescaling every pixel. The original 
pixels are in the range 0 to 16, the new set of pixels should be linearly 
rescaled to be in the range specified by the user. 


McMaster, 2024"""

def readFile():
    nums = []
    
    file = open("digits.txt", "r")
    
    for line in file:
        x = line.split()
        for i in range(len(x)):
            x[i] = int(x[i])
            
        nums.append(x)
        
    file.close()
    
    return nums

def rescale(nums, nMin, nMax):
    m = (nMax - nMin)/16
    b = nMin
    
    nNums = []
    for line in nums:
        r = []
        for n in line:
            r.append(m * n + b)
        nNums.append(r)
        
    return nNums

def writeTo(nNums):
    file = open("digits_rescaled.txt", "w")
    
    for line in nNums:
        o = ""
        for value in line:
            o += f"{value:.2f} "  # Formatting to two decimal places
        file.write(o.strip() + "\n")
    
    file.close()

writeTo(rescale(readFile(), 10, 15))
    