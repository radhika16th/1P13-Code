""" 
ENG 1P13. Computing 4 Lab, Activity 2.

You can run the code below to check your predictions.

McMaster, 2024"""


volume = 3  
x = volume >= 3 and volume < 8
#1  2  3  4  5  6  7  8  9  10  11 
print(x)

volume = 6  	
y = volume == 5 and volume > 10
#1  2  3  4  5  6  7  8  9  10  11 
print(y)
	
volume = 1  
m = not(volume >= 3 and volume < 8) 
#1  2  3  4  5  6  7  8  9  10  11
print(m)

volume = 1   
n = not volume == 5 or volume >10 
#1  2  3  4  5  6  7  8  9  10  11
print(n)
