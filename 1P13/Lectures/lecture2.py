#%% creating variables
name = "radhika"
age = 18
decimal = 4.5

type(name) #to get the type of the variable on there
len(name) #to get the length of the string, name

decimal = 5.2 # new assignment of decimal
print(age, decimal, sep=",")

#%% converting fahrenheit to celcius 
fahrenheit = 100
celcius = (5 / 9) * (fahrenheit - 32)
print(celcius)

# 5 + 3 --> the numbers are called operands, '+' is the operator
# adding strings together --> concatenation
# you can multiply strings to return the string that many times

#%% user input
num = int(input("enter your number: ")) 
print(str(num))
type(num)

#%% Exercise
print("\nhello", end="\n")

bill = float(input("what's your bill amount: "))
format(bill, ".2f") # formatting to get to 2 decimal places

tip = float(input("giving any tips (enter %)?: "))
tip = bill * (tip / 100)

tax = round(bill * 0.13, 2)
total = round(bill + tip + tax, 2) #rounding to get to 2 decimal places

print("Subtotal: " + str(bill + tip) + "\n" + "Tax: " + str(tax) + "\n" + "Total: " + str(total))

#%% using f"" to print
print(f"{name} is {age} years old") # the {} lets you take the variable name inside the ""
print(f"Total: ${total:.3f}") # to get different floating points

#%% no precision issues for integers in python
# 10 / 2 --> return as a float
# 10 // 2 --> truncates the decimal, floor division
# 10 % 3 --> remainder, modulus

#%% change in coins:
cents = 560

toons = cents // 200
cents %= 200

loons = cents // 100
cents %= 100

quarts = cents // 25
cents %= 25

dimes = cents // 10
cents %= 10

nicks = cents // 5
cents %= 5

print(toons, loons, quarts, dimes, nicks, cents)

#%% random
import random

print(random.randint(1, 100))