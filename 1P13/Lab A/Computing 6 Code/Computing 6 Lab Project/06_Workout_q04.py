""" 
ENG 1P13. Computing 6 Lab, Workout Exercise 4.

Starting with the list of the previous exercise, write Python statements 
to do the following: 
    • Append “apple” and 76 to the list.
    • Insert the value “cat” at position 3.
    • Insert the value 99 at the start of the list.
    • Find the index of “hello”.
    • Count the number of 76s in the list.
    • Remove the first occurrence of 76 from the list.
    • Remove True from the list.
    
In each case, try to find as many different ways as you can to accomplish 
the operation (without writing a loop). 

McMaster, 2024"""

myList = [76, 92.3,"hello", True, 4, 76]

myList.append("apple")
myList.append(76)

myList.insert(3, "cat")
myList.insert(0, 99)

print(myList)

# Find the index of “hello”
for i in range(len(myList)):
    if myList[i] == "hello":
        print(i)     
        #myList.index("hello")
        
# Count the number of 76s in the list
c = 0
for i in range(len(myList)):
    if myList[i] == 76:
        c += 1
print(c)
#print(myList.count(76))

# Remove the first occurrence of 76 from the list
myList.pop(myList.index(76))
myList.pop(myList.index(True))
print(myList)