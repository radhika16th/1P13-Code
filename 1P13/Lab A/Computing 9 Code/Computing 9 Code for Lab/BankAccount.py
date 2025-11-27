""" ENG 1P13. Computing 9, Exercise 2.

Design a class which creates bank account objects.

Sam Scott, McMaster, 2024"""


####    YOUR CODE HERE    ####

class BankAccount:
    def __init__(self, name, account_id):
        self.name = name
        self.account_id = account_id
        self.balance = 0.00
        self.annual_interest_rate = 0.25
        
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            print("ERROR: Invalid amount")
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("ERROR: Can't withdraw more than balance")
        
    def get_monthly_interest(self):
        monthly_interest = (self.annual_interest_rate / 12) * self.balance
        return round(monthly_interest, 2)
    
    def get_statement(self):
        monthly_interest = self.get_monthly_interest()
        return f"Statement: \nName: {self.name}\nAccount ID: {self.account_id}\nBalance: {self.balance}\nMonthly Interest: {monthly_interest}"
    
    def __str__(self):
        return f"Name: {self.name}\nAccount ID: {self.account_id}\nBalance: {self.balance}"
    
if __name__ == "__main__":
   b = BankAccount("spiderman", "1000") 
   b.deposit(100)
   b.withdraw(50)
   print(b.get_statement())
   print(b)