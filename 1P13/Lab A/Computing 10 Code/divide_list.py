def divide_list(a, i, j):
    return a[i]/a[j]

l = [3, "w", 0, 6, 3, 4, 5, 7]
    
try:
    print(divide_list(l, 0, 1))
    print(divide_list(l, 0, 2))
    print(divide_list(l, 0, 100))
except ZeroDivisionError:
    print("can't divide by 0")
except TypeError as e:
    print(f"TypeError: {e.args[0]}")
except IndexError:
    print("index out of bounds!")
except NameError:
    print("bad variables!")