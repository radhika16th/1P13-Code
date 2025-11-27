"""
ENG 1P13. Computing 10 Lab, Pre-Lab Debrief Exercise 2.

Write a get_int(min_value, max_value) function. This function should ask 
the user to enter an integer. If the user enters a value below the minimum 
or above the maximum, it should print an error message and ask the user to 
try again. Use exception handling to reject non-integer inputs, print an 
error message, and ask the user to try again. The function should return 
the final value. Test your code thoroughly.

McMaster, 2024
"""

def get_int(min_value, max_value):
    while True:
        try: 
            user = int(input("enter an integer: "))
            
            if user > max_value:
                print("Invalid entry, user entered number higher than expected. Try again.")
            elif user < min_value:
                print("Invalid entry, user entered number lower than expected. Try again.")
            else: 
                return user
        
        except ValueError:
            print("Entry is not an integer! Try again.")
        
result = get_int(1, 10)
print(f"You entered: {result}")