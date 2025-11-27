"""
A simple demonstration of text file input and output.

Sam Scott, McMaster University, 2024
"""
print("Enter filenames for the clone.")

from_filename = input("From: ")
file = open(from_filename)

to_filename = input("To: ")
clone = open(to_filename,"w")

for line in file:
    clone.write(line)

file.close()
clone.close()

print("I copied",from_filename,"to",to_filename)