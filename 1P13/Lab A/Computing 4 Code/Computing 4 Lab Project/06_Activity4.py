""" 
ENG 1P13. Computing 4 Lab, Activity 4.

Write your black box test cases in comments below for the imported function.

Use the following format:
    
    TEST CASE #
	Date: 
		Inputs: 
		Expected Output: 
		Actual Output:
    	Result:

Then you can run the calculate_pay function (it's been imported from calculate_pay.py)

    calculate_pay(your inputs here)

Once you feel you have adequately tested, try looking at the code for the 
function in calculate_pay.py and fix any errors you find. Then rerun the test 
cases.

McMaster, 2024"""


from calculate_pay import calculate_pay
"""This function returns an employee's weekly pay.

   Inputs: sales = dollar value of weekly sales the employee is
                   responsible for
           hours = number of hours worked
           rate  = hourly rate of pay in dollars

   Output: Base pay is hours * rate.
           10% bonus if sales are over $1000.
           Hours over 40 paid as "time and a half".
"""

"""
TEST CASE #1 : Normal
	Date: Oct 08, 2024
      	Inputs: sales = 500, hours = 35, rate = 20
      	Expected Output: 700
      	Actual Output: 700
	Result: Pass
    
TEST CASE #2: Boundary
	Date: Oct 08, 2024
      	Inputs: sales = 1000, hours = 35, rate = 20
      	Expected Output: 700
      	Actual Output: 770
	Result: Fail

TEST CASE #3: Path
	Date: Oct 08, 2024
      	Inputs: sales = 500, hours = 42, rate = 20
      	Expected Output: 800 + 60 = 860
      	Actual Output: 1260
	Result: Fail
    
TEST CASE #4: Special
	Date: Oct 08, 2024
      	Inputs: sales = 500, hours = 35, rate = 20
      	Expected Output: 0
      	Actual Output: -700
	Result: Fail
"""
print("Test case #1: ", calculate_pay(500, 35, 20))
print("Test case #2: ", calculate_pay(1000, 35, 20))
print("Test case #3: ", calculate_pay(500, 42, 20))
print("Test case #4: ", calculate_pay(500, -35, 20))