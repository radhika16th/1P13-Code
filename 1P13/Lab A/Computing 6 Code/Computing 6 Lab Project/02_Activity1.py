"""
ENG 1P13. Computing 6 Lab, Activity 1.

Write a program that gets a sentence from the user, splits it into a list
of words, then creates and prints a string that represents the length of
each word.

Use split and join for this.

For example:
 “The brown fox jumped over the dog”
 “3, 5, 3, 6, 4, 3, 3”

McMaster, 2024"""

user = str(input("Enter a string: "))

x = user.split()
ans = []

for a in x:
    ans.append(str(len(a)))

print(", ".join(ans))