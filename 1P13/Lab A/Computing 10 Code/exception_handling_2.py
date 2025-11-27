"""
Exception Handling Option 2

1P13 Lecture 43b: Exception Handling
Sam Scott, McMaster University, Winter 2024
"""

print("The generic term for an if statement")
print("1. Branching statement")
print("2. Selection statement")
print("3. Decision statement")
print("4. One way statement")

print("\n\nMake your choice...")

'''while True: # or flag variable
    try: 
        response = int(input())
        break # if exception, this doesn't get executed. 
        
        # flag = False
    except ValueError:
        print("That was not even a number! Try again.")'''
        
response = None

while response == None:
    try: 
        response = int(input())
    except ValueError:
        print("That was not even a number! Try again.")
    
if response == 2:
    print("\n\nYou got it right. Well done.")
else:
    print("\n\nSorry, better luck next time.")
    print()
