""" ENG 1P13. Computing 7, Activity 2.

Given the string x = " tree, leaf, root ", use string operators, functions, 
and methods to print the following outputs:
    ' TREE, LEAF, ROOT  tree, leaf, root '
    'tree, leaf, root'
    '[' tree', 'leaf', 'root ']'
    '18' (the length of the string)

McMaster, 2024"""

x = " tree, leaf, root "

up = x.upper() + x.lower()
noSpace = x.strip()
l = x.split(", ")

print(up,"\n",noSpace,"\n",l,"\n",len(x))