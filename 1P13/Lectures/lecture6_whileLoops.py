#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct  7 12:33:59 2024

@author: radhika
"""

import math

num = float(input("enter a number, non-negative: "))
while num < 0:
    print("it's a negative number.")
    num = float(input("enter a number, non-negative: "))
    
root = math.sqrt(num)
print(f"the square root of {num} is {root}.")

#%% count back
count = 10

while count >= 1:
    print(count)
    count-=1
    
print("done")

#%%
count = 1

while count <= 10:
    print(count)
    count += 2
    
#%%
num = int(input("enter the number: "))
factorial = 1
count = 1

while count <= num:
    factorial *= count
    count += 1

print(factorial)

#%%
def get_sum(sentinel):
    print(f"enter number or {sentinel}: ")
    
    user_input = input()
    total = 0
    while user_input != sentinel:
        num = float(user_input)
        total += num
        user_input = input()
        
    return total

