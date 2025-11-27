""" 
ENG 1P13. Computing 5 Lab, Workout Exercise 11.

Write a function convert_base(n, b). This function should return a string 
that represents the positive, non-zero integer n in base b.

The full algorithm is given in Exercise 11 of Computing 5 Exercises on Avenue. 

Here’s the basic idea…
    1245 % 10 = 5 (rightmost decimal digit)
    1245 // 10 = 124 (the rest of the number)

    1245 % 16 = 13 (“D” = rightmost hexadecimal digit)
    1245 // 16 = 77 (the rest of the number)

    Repeat until you get to 0 (1245 = 4DD16)

McMaster, 2024"""

num = int(input("enter number: "))
base = int(input("enter the base: "))

def convert_base(num, base):
    answer = ""
    while num != 0:
        rem = num % base
        if rem > 9:
            rem = chr(rem + 55)
        answer = str(rem) + answer 
        
        num //= base     
    return answer

print(convert_base(num, base))
