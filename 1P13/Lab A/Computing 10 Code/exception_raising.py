"""
Exception Raising Example. Change the arguments to drawTriangle to trigger
an exception

Sam Scott, McMaster University, Winter 2024
"""

def drawTriangle(a, b, c):
    """The idea is that this function takes 3 interior angles and draws
    the corresponding triangle. Can you make this work with a turtle?"""
    if type(a) != int or type(b) != int or type(c) != int:
        raise Exception("Parameters must be integers")
    if a+b+c != 180:
        raise Exception("Invalid Triangle")

    # triangle drawing code goes here - can you write it? (could be tricky)
    print("Let's pretend I just drew a triangle!")

def drawSomeTriangles():
    drawTriangle(22, 85, 180-22-85)
    drawTriangle(22, 85.4, 72)


try:
    drawSomeTriangles()
except Exception as e:
    print(e.args[0])