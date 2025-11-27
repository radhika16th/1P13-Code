# DO NOT ALTER THE PLAYER OR MAKE_GRID CODE IN ANY WAY
from random import seed, randint

class Player:
    def __init__(self, player_num):
        seed(player_num)

    def shoot(self):
        """ returns [row, column, power] """
        return [randint(0,9), randint(0,9), randint(1,4)]

def make_grid():
    grid = []
    for i in range(10):
        grid.append([9]*10)
    return grid

# YOUR CODE GOES BELOW THIS LINE
'''def play(player):
    score = 0
    shots = 0
    grid = make_grid()
    
    for i in range(100):
        move = player.shoot()
        
        if grid[move[0]][move[1]] < 0:
            break
        
        grid[move[0]][move[1]] -= move[2]
        shots += 1
        
        if grid[move[0]][move[1]] < 0:
            grid[move[0]][move[1]] = 0
            score += 1
            
        if grid[move[0]][move[1]] <= 5:
            grid[move[0]][move[1]] = 0
    
    return [shots, score, grid]'''

def play(p):
    grid = make_grid()
    
    shots = 0
    while shots < 100:
        shot =  p.shoot() 
        row = shot[0]
        col = shot[1]
        power = shot[2]
        
        shots += 1
        
        if grid[row][col] <= 0:
            break
        
        grid[row][col] -= power
        if grid[row][col] < 0:
            grid[row][col] = 0
            
    score = 0
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] <= 5:
                grid[r][c] = 0
                score += 1
                
        
    return shots, score, grid
        
p = Player(199)
print(play(p))