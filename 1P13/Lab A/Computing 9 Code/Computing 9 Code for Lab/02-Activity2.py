"""ENG 1P13. Computing 9, Activity 2.

Sam Scott, McMaster, 2024"""


####    YOUR CODE HERE    ####

import poll

fruit_poll = poll.Poll("What's your favourite fruit?", ["Apple", "Banana", "Mango", "Orange"])
fruit_poll.open_poll()

user = input("Enter 't' if you want to vote: ")

while user == "t":
    option = int(input("Enter the option: "))
    fruit_poll.vote(option)
    user = input("Enter 't' if you want to vote: ")
    
fruit_poll.close_poll()

print(fruit_poll)