"""ENG 1P13. Computing 9, Pre-Lab Debrief Exercise 1.

Create a class for online polls.

Sam Scott, McMaster, 2024"""

"""class Poll:
    def __init__(self, question, options):
        self.question = question
        self.options = options
        self.votes = [0] * len(options)
    
    def get_votes(self, option):
        return self.votes[option]
    
    def add_vote(self, option, vote):
        self.votes[option] += vote
    
    def __str__(self):
        return f"{self.question}\n{self.options[0]}: {self.votes[0]}\n{self.options[1]}: {self.votes[1]}\n{self.options[2]}: {self.votes[2]}\n{self.options[3]}: {self.votes[3]}"
    
p = Poll("What's your favourite fruit?", ["Apple", "Banana", "Mango", "Orange"])

p.add_vote(0, 5)
p.add_vote(1, 6)
p.add_vote(2, 10)
p.add_vote(3, 5)

print(p)"""

class Poll:
    """ This class can be used to instantiate polls. """
    # object --> self
    def __init__(self, question : str, options : list):
        self.question = question
        self.options = options
        self.votes = [0] * len(options)
        self.poll_open = False
        
    def open_poll(self):
        self.poll_open = True
        
    def close_poll(self):
        self.poll_open = False
        
    def vote(self, option):
        if not self.poll_open:
            print("ERROR: Poll is not open")
        elif option < 1 or option > len(self.options):
            print("ERROR: Invalid option")
        else:
            self.votes[option - 1] += 1
    
    def get_votes(self, option):
        if option < 1 or option > len(self.options):    
            print("ERROR: Invalid option")
            return -1
        return self.votes[option - 1]
            
    def get_leader(self):
        leader = 0
        for i in range(1, len[self.votes]):
            if self.votes[i] > self.votes[leader]:
                leader = i
        return self.options[leader]
    
    def __str__(self):
        return f"{self.question}\n{self.options[0]}: {self.votes[0]}\n{self.options[1]}: {self.votes[1]}\n{self.options[2]}: {self.votes[2]}\n{self.options[3]}: {self.votes[3]}"  
        
if __name__ == "__main__":    
    p1 = Poll("What's your favourite fruit?", ["Apple", "Banana", "Mango", "Orange"])
    p = Poll("question", ["op1", "op2", "op3", "op4"])
    
    p1.open_poll()
    p1.vote(1)
    
    print(p1)
    print(p)
    
