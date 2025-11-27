# ord() --> lexicalgraphical order (Unicde)
# abs() --> negative nums to positive

# import sys
# sys.float_info.epsilon --> difference between 1.0 and the least value greater than 1.0 that is representable as a float

#%%
age = int(input("how old are you: "))

if age >= 45:
    print("you're old\ntoo bad for you")
else: 
    print("good for you")
    if age <= 12:
        print("junior discount")
    
print("goodbye")

#%% 
n = int(input("enter num: "))

if (n % 2 == 0):
    print("that's an even number!")
else:
    print("that's an odd number!")
    
print("goodbye")

#%%
n = int(input("enter the number: "))

def numCheck():
    if (n < 1):
        return "low"
    elif (1 <= n <= 10):
        return "good"
    else:
        return "high"
    
print(numCheck(n))