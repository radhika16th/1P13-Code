""" 
ENG 1P13. Computing 10 Lab, Workout Exercise 8 Solution.

Now change the implementation of your BankAccount object in some way, but 
without changing the interface. Here is an example idea: 
The bank account now tracks monthly instead of annual interest… 

McMaster, 2024"""

class BankAccount:
    def __init__(self, name, account_id):
        self.name = name
        self.account_id = account_id
        self.balance = 0.00
        self.monthly_interest_rate = 0.25 / 12
        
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
        monthly_interest = self.monthly_interest_rate * self.balance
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