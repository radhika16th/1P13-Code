#%%
a = [1, 2, 3]
b = a
b = [4, 5, 6]

print(a, b)

#%%
# a holds a reference to that list, and then when b is equal to a, then b
# also holds a reference to that list. It's the address, where to find
# that list. So when b[0] is 10, then it goes to the address, and changes 
# the value.

# use id(var) to get the address
a = [1, 2, 3]
b = a
b[0] = 10

print(a, b)

#%%
a = [1, 2, 3]
b = a
b[0] = 10

def foo(a):
    a[1] = -1
    
foo(b)
print(a, b)

#%%
def doubler(a):
    for i in range(len(a)):
        a[i] *= 2
        
    return a

a = [1, 2, 3]
print(doubler(a))

#%%
def doublers(a):
    """b = []
    for i in range(len(a)):
        b.append(a[i]*2)
        
    return b"""
    return [a[i] * 2 for i in range(len(a))]
    
a = [1, 2, 3]
print(doublers(a))

#%%
scores = [ ["Sam", 0],
           ["Rosa", 100],
           ["Anne", 90] ]

def best_player(scores):
    best_name = scores[0][0]
    best_score = scores[0][1]
    
    for row in scores:
        if row[1] > best_score:
            best_name = row[1]
            best_score = row[0]
    return best_name

print(best_player(scores))

#%%
def rect(r, c):
    for i in range(r):
        
        for j in range(c):
            print(j, end=" ")
        print()
        
rect(3, 5)

#%%