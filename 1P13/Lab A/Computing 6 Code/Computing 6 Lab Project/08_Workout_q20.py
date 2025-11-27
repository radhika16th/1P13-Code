""" 
ENG 1P13. Computing 6 Lab, Workout Exercise 20.

Read from a CSV file that contains 100 integers and add the integers 
to a list. Read from another CSV file that has 100 integers and add them to 
another list. Compare the two lists at each index and create an output CSV 
file that contains the highest value from the original files at each index. 

Use your solution to Exercise 16 to create the two input files.  

McMaster, 2024"""

file = open("try.txt")

for line in file:
    x = line.split(", ")
    
    nums = []
    for a in x:
        nums.append(int(a))
        
file.close()

file = open("try2.txt")

for line in file:
    x = line.split(", ")
    
    nums2 = []
    for a in x:
        nums2.append(int(a))
        
file.close()

print(nums)
print(nums2)

file = open("output.txt", "w")

for i in range(len(nums)):
    if nums[i] > nums2[i]:
        file.write(str(nums[i]) + ", ")
    else:
        file.write(str(nums2[i]) + ", ")
        
file.close()