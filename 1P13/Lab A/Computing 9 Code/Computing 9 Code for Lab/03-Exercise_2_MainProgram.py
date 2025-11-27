""" ENG 1P13. Computing 9, Exercise 2. Main program.

Import your bank account class and create two bank accounts. Manipulate and 
test the objects.

Sam Scott, McMaster, 2024"""

import BankAccount

p1 = BankAccount.BankAccount("Person 1", 1)
p2 = BankAccount.BankAccount("Person 2", 2)

p1.deposit(100)
p1.withdraw(10)

p2.deposit(100)
p2.withdraw(10)

print(p1.get_statement())
print()
print(p2.get_statement())