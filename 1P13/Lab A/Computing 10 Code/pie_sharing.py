"""
How many exceptions can you shake out of the following code?
- tip: press the red interrupt button on the Spyder shell

Sam Scott, McMaster University, Winter 2024
"""
try:
    num_slices = int(input ("How many slices? "))
    num_friends = int(input("How many friends? "))
    
    if num_slices % num_friends != 0:
        print("I can't divide it evenly!")
    
    else:
        print(f"Each friend gets {num_slices / num_friends:.0f} slices")
except ValueError as e:
    print(f"that wasn't an integer! \nMessage: {e.args[0]}")
except ZeroDivisionError:
    print("can't divide by zero!")
except: # handles keyboard errors too
    print("something else went wrong")