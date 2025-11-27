""" The Accumulator Pattern

This is a common loop pattern in which you define an variable
that "accumulates" value or values. You initialize the variable,
then start looping, and each time through the loop you update
the variable.

See Section 6.5.1 of the textbook for a longer discussion.

Sam Scott, McMaster University, 2024"""

#### Accumulator pattern

# initialize a variable
# start looping
    # do stuff... (optional)
    # update the variable on each iteration of the loop
    # do more stuff... (optional)

## Accumulator Pattern for a Sum

total = 0                # initialize

for n in range(1, 11):   # loop
    print(n)             
    total = total + n    # update

print("Sum:",total)

## Accumulator Pattern to Track the Previous Item

previous = float(input("Enter a number: "))        # initialize

for n in range(5):                                 # loop
    current = float(input("Enter a new number: "))
    print("Difference from previous =", current - previous)
    previous = current                             # update
