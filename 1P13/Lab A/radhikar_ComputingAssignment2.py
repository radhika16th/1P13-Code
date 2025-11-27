"""
Name: Raadhikka Gupta
Student Number: 400557687
Purpose: This program has a collection of games: Number Guess, Modified Rock-Paper-Scissors-Lizard-Spock, 
and Coin Flip using the console. It allows the user to play by taking input, call the game function and output points 
based on if they win, lose, or tie.
"""

# Import Statements
import random

# Game and Game Run functions
def play_number_guess(guess):
    """
    The function plays Number Guess game, where the player guesses a number, and the computer 
    rolls and adds the two dice rolls, and the player's guess needs to be close to the computer's roll.

    Parameters:
    player_guess: An int param of the player's guess for the sum of two dice rolls (between 2 and 12).

    Returns:
    score: An int variable of the score earned in the game round.
    
    Output:
    Prints the game's name, player's guess, computer's roll, and the score received.
    """
    
    computerRoll = random.randint(1, 6) + random.randint(1, 6)
    difference_in_rolls = abs(computerRoll - guess) # Calculates the difference between guess and computer roll, for point distribution.
    score = 0
    
    # Allocates points based on how far apart were the guess and computer rolls.
    if difference_in_rolls == 0:
        score += 10
    elif difference_in_rolls <= 2:
        score += 5
    elif difference_in_rolls <= 4:
        score += 1
        
    print(f"\nNumber Guess: The number was {computerRoll}! You guessed: {guess}. You recieved {score} points.")
    return score

def computer_move_mrpsls(computerChoice):
    """
    The function is a helper function to play_mrpsls(move) function, it assigns the number picked 
    by the computer to a move that the computer plays.
    
    Parameter: 
    computerChoice: A random int number from 1-5.
    
    Returns:
    computerMove: A str variable dictating the computer's move.
    """
    if computerChoice == 1:
        computerMove = "rock"
    elif computerChoice == 2:
        computerMove = "paper"
    elif computerChoice == 3:
        computerMove = "scissors"
    elif computerChoice == 4:
        computerMove = "lizard"
    else:
        computerMove = "spock"
        
    return computerMove

def play_mrpsls(move):
    """
    The function plays the Modified RPSLS game, where the player chooses a move, and the computer 
    selects a random move.

    Parameters:
    player_move: A str param of the player's chosen move ('rock', 'paper', 'scissors', 'lizard', 'spock').

    Returns:
    score: An int variable of the score earned in the game round.
    
    Output: 
    Prints the game's name, the player's move, the computer's move, and the score received.
    """
    
    computerChoice = random.randint(1, 5)
    computerMove = computer_move_mrpsls(computerChoice)
    score = 0
    
    # Determines the result and adds the score
    if move == computerMove:
        score += 5
    elif move == "rock":
        if computerMove == "scissors" or computerMove == "spock":
            score += 10
    elif move == "paper":
        if computerMove == "rock" or computerMove == "lizard":
            score += 10
    elif move == "scissors":
        if computerMove == "paper" or computerMove == "spock":
            score += 10
    elif move == "lizard":
        if computerMove == "scissors" or computerMove == "rock":
            score += 10
    elif move == "spock": 
        if computerMove == "paper" or computerMove == "lizard":
            score += 10
    else:
        print("\nTnvalid Entry!\nYou will be returned to the main menu, and you can enter the game again, with corrected entry.\nThis will not affect your score.")
            
    print(f"\nModified RPSLS: You played {move}, Computer played {computerMove}. You recieved {score} points.")
    return score

def convert_flip_number(coinFlip):
    """
    The function is a helper function to play_coin() function, converts the integer coinFlip 
    represented by '0' or '1' to 'H' or 'T'.

    Parameters:
    coinFlip: A int param of '0' or '1'.

    Returns:
    str: A string with '0' replaced by 'H' or '1' replaced by 'T'.
    """
    if coinFlip == 1:
        return "T"
    else:
        return "H"

def play_coin():
    """
    The function plays the Coin Flip game, where if tails, the player flips until heads is flipped, 
    earning 2 points each time, and if heads, the player flips until two more heads are flipped, 
    earning 1 point for each tails.

    Returns:
    score: An int variable of the score earned in the game round.
    
    Output: 
    Prints the game's name, the record of flips made, and the score received.
    """
    
    score = 0
    coinFlip = random.randint(0, 1) # 0 = heads, 1 = tails
    flipTracker = convert_flip_number(coinFlip) + " "
    
    if coinFlip == 1: # When flip is tails.
        coinFlip = random.randint(0, 1)
        flipTracker += convert_flip_number(coinFlip) + " " 
        while coinFlip == 0: # Continue as long as it's not heads, and add score.
            score += 2
            coinFlip = random.randint(0, 1)
            flipTracker += convert_flip_number(coinFlip) + " " 
    else: # When flip is heads.
        headCount = 0
        while headCount < 2: # Continue as long as two more heads aren't flipped, and add score.
            coinFlip = random.randint(0, 1)
            flipTracker += convert_flip_number(coinFlip) + " " 
            if coinFlip == 1: 
                score += 1
            else:
                headCount += 1
    
    print(f"Coin Flips: Coin Flips that occured: {flipTracker}. You recieved {score} points.")
    return score

def games_room(name):
    """
    The main function to handle the game room, allowing the player to choose games and earn points, and it 
    continues until the player chooses to quit.

    Parameters:
    player_name: A str param of the player's name.

    Returns:
    score: An int variable of the score earned in the game round.
    
    Output:
    Prints the current score, game options, and any points deducted for invalid entries.
    """
    
    print(f"Hello {name}! Welcome to the games room!\n")
    score = 0
    quitPlay = False
    
    # Continue while the player doesn't quit.
    while quitPlay != True:
        print("--------------------------------------------------------------")
        print("Your current score: ", score)
        print("Here you can pick 3 games to play from:\n\t1. Number Guess\n\t2. Rock, Paper, Scissors, Lizard, and Spock\n\t3. Coin Flip\n\tOr Enter Capital 'Q' to quit")
        userChoice = input("Your choice: ")
        print("--------------------------------------------------------------")
        
        # Picks the game, quits, or deducts points randomly from 1-10, based on the player's input.
        if str(userChoice) == 'Q':
            quitPlay = True
        elif int(userChoice) == 1:
            guess = int(input("Enter your guess (number from 2-12): "))
            score += play_number_guess(guess)
        elif int(userChoice) == 2:
            move = str(input("Enter your move ('rock', 'paper', 'scissors', 'lizard', 'spock'): "))
            score += play_mrpsls(move)
        elif int(userChoice) == 3:
            score += play_coin()
        else:
            pointDeduct = random.randint(1, 10)
            score -= pointDeduct
            print(f"You entered a number outside of what was listed. You lost {pointDeduct} points.")
            
    return score

def print_signature():
    """
    Prints the signature that includes the student's name, number, course, and instructor details.
    """
    print("Raadhikka Gupta\n400557687\nEngineering I\nENGINEER 1P13A: Integrated Cornerstone Design Projects in Engineering,\nDr. Sam Scott\nWinter 2024")

# Where the program begins.
print_signature()
userName = str(input("Please enter your name: "))
print("Thank you for playing!\nYour score was: ", games_room(userName))