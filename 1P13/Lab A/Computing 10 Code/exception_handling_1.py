"""
Exception Handling Option 1

1P13 Lecture 43b: Exception Handling
Sam Scott, McMaster University, Winter 2024
"""

print("The generic term for an if statement")
print("1. Branching statement")
print("2. Selection statement")
print("3. Decision statement")
print("4. One way statement")

print("\n\nMake your choice...")

try:
    response = int(input())
    if response == 2:
        print("\n\nYou got it right. Well done.")
    else:
        print("\n\nSorry, better luck next time.")
        print()
except ValueError:
    print("That was not even a number! Try again.")