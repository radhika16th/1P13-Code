""" 
ENG 1P13. Computing 8 Lab, Activity 2.

Take a look at numbers.txt in the folder for this week’s code. 

Write a program that reads each line from numbers.txt and produce a 1D 
list of all the numbers 

Write a program that reads each line from numbers.txt and produce a 2D 
list of the numbers for each line in the text file

McMaster, 2024"""

def TwoD_List():
    file = open("numbers.txt", "r")
    numList = []
    
    for line in file:
        x = line.split()
        numList.append(x)
        
    print(numList)
    
    file.close()
    
#TwoD_List()

def OneD_List():
    file = open("numbers.txt", "r")
    numList = []
    
    for line in file:
        x = line.split()
        for i in x:
            numList.append(i)
            
    print(numList)
    
    file.close()

OneD_List()