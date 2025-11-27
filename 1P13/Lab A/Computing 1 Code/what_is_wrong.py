""" This program is broken. It's supposed to take an integer percentage
from the user that represents how much of a pie they want. Then it outputs
the correct angle to cut as an integer, rounded down.

For example if the user wants 23% of the pie, the angle should be 82
(82.8 rounded down is 82).

But it doesn't work very well (try it).

Can you figure out what's wrong and fix it? Can you think more than one
way to fix it?

Sam Scott, McMaster University, 2024"""

## Input
print("I have a delicious pie. What percentage of the pie do you want? ")

## Processing
percentOfPie = int(input())
areaOfPie = percentOfPie // 100 * 360

## Output
print("Your piece will have an arc angle of about", areaOfPie, "degrees")