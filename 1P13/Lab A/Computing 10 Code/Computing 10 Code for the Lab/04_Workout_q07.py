""" 
ENG 1P13. Computing 10 Lab, Workout Exercise 7 Solution.

Last week, you created a Bank class. Now it’s time to apply information 
hiding to your design. 

Make all instance variables private, decide which getter and setter methods 
are appropriate for each class, and update your class diagram. 

Then implement the changes in code. Be sure to include boundary and type 
checking (with Exception raising) in each method to make sure calling it 
doesn’t put your object into an illegal state. 

Here are some notes for the class: 
    - You can’t deposit or withdraw a negative quantity from a bank account. 
    - Names and ids can be changed, but there are formatting rules. 
    - Etc. 

McMaster, 2024"""

class BankAccount:
    def __init__(self, name, account_id):
        self.__name = name
        self.__account_id = account_id
        self.__balance = 0.00
        self.__annual_interest_rate = 0.25
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("ERROR: Invalid amount")
        
    def withdraw(self, amount):
        if type(amount) != float and type(amount) != int:
            raise Exception("Not Integer.")
        elif amount <= self.__balance:
            self.__balance -= amount
        else:
            print("ERROR: Can't withdraw more than balance")
        
    def get_monthly_interest(self):
        monthly_interest = (self.__annual_interest_rate / 12) * self.__balance
        return round(monthly_interest, 2)
    
    def get_name(self):
        return self.__name
    
    def get_accountid(self):
        return self.__account_id
    
    def get_balance(self):
        return round(self.__balance, 2)
    
    def get_statement(self):
        monthly_interest = self.get_monthly_interest()
        return f"Statement: \nName: {self.__name}\nAccount ID: {self.__account_id}\nBalance: {self.__balance}\nMonthly Interest: {monthly_interest}"
    
    def set_name(self, nName):
        self.__name = nName
        
    def set_account_id(self, nAI):
        self.__account_id = nAI
        
    def __str__(self):
        return f"Name: {self.__name}\nAccount ID: {self.__account_id}\nBalance: {self.__balance}"
    
if __name__ == "__main__":
   b = BankAccount("spiderman", "1000") 
   b.deposit(100)
   b.withdraw(50)
   print(b.get_statement())
   print(b)