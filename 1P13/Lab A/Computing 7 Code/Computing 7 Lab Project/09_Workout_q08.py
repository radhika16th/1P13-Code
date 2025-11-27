""" ENG 1P13. Computing 7 Lab, Exercise 8.

Write a function password_check (password) that returns True if password 
is valid, and False if it is not. Valid passwords must be 8 or more 
characters long, must contain upper and lower case letters and at least 
one digit.

McMaster, 2024"""

def password_check(password):
    count = 0
    if len(password) >= 8:
        count += 1
    
    for i in password:
        if i.isupper():
            count += 1
            break
    
    for i in password:
        if i.islower():
            count += 1
            break
        
    for i in password:
        if i.isdigit():
            count += 1
            break
    
    print(count)
    if count >= 4:
        return True
    else:
        return False
    
print(password_check("1"))
print(password_check("aB3"))
print(password_check("aB324eww"))
print(password_check("dfsjnskjgnf"))
print(password_check("FNWEFURWGIRUWGIURG"))
print(password_check("1343524646365"))