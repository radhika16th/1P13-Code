""" 
ENG 1P13. Computing 3 Lab, Activity 1.

Once you have completed the code tracing in the .docx file, run the code here 
see the outputs!

McMaster, 2024"""


####    SOLUTION CODE HERE    ####
def foo2 (a, c, d):  
    return a+c-d  
def foo (a, c):  
    d = 0  
    d = a * c  
    a = a + 2  
    return foo2(d,a,c)  
a = 1  
b = 2  
print(foo(a, b))  
print(a)
