"""
A function for white box testing. May contain bugs.
Can you write test cases that would identify them?

Sam Scott, McMaster University, Fall 2024
"""

def calculate_pay(sales, hours, rate):
    """This function returns an employee's weekly pay.

       Inputs: sales = dollar value of weekly sales the employee is
                       responsible for
               hours = number of hours worked
               rate  = hourly rate of pay in dollars

       Output: Base pay is hours * rate.
               10% bonus if sales are over $1000.
               Hours over 40 paid as "time and a half".
    """
    if hours <= 0 or rate <= 0 or sales <= 0:
        return 0
    
    if sales > 1000:
        rate = rate * 1.10

    if hours > 40:
        return (hours - 40) * rate * 1.50 + (rate * 40)

    return hours * rate