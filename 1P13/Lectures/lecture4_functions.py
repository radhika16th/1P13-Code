#%%

def compute_tax(amount, rate):
    """Compute and show the tax on an amount""" # when you type help(func) on the console, it will give you instructions on what the function is about. 
    tax = amount * rate
    print(f"The tax on ${amount:.2f} is ${tax:.2f}.")
    
def compute_tax2(amount, rate):
    """Compute and return the tax on amount, according to the given rate"""
    tax = amount * rate
    return tax

def hello():
    return

a = float(input("What's the amount: "))
b = float(input("What's the rate of tax: "))
compute_tax(a, b)

t = compute_tax2(a, 0.13)
print(f"The tax is ${t:.2f}.")
print(compute_tax2(100, 0.13))

hello()
print(hello()) # prints nonetype

#%%
def sum_sequence(n):
    """Returns sum of ints from one to n"""
    s = n * (n + 1) // 2
    return s
    
print(sum_sequence(10))

# in recursion
def rec_sum(n):
    if n == 1:
        return 1
    else:
        return n + rec_sum(n-1)
    
print(rec_sum(10))
