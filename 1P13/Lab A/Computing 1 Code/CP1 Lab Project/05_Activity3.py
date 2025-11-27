""" 
ENG 1P13. Computing 1 Lab, Activity 3.

Consider an IPO program that converts pounds to kilograms. What should the 
inputs and outputs be for this program?

Make a flow chart for this program. Use https://app.diagrams.net/ or a similar 
tool.

Export your flowchart as a .pdf and move it into this Spyder project.

Using the flowchart you created, implement the code that converts pounds to 
kilograms below.

McMaster, 2024"""

####    YOUR CODE HERE    ####

pound = int(input("Enter pounds: "))

kg = pound/2.202

print(f"{kg:.2f}")