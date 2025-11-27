"""
Name: Raadhikka Gupta
Student Number: 400557687
Purpose: This program has a collection of functions that put together the game Wordle. The 
functions take the words provided, choose a word, keep count of what letters the user 
enters that are not part of the word, and score guesses
"""

# Import statements
import random

# Game helper functions
def load_words(filename):
    """
    The function opens the file, adds each word to a list if it has the same length as the 
    first word and contains only alphabets, and closes the file; it also returns False if 
    the list of words is empty.
    
    Parameter: 
    filename: A txt file containing a list of words.
    
    Returns:
    False, if the length of wordList is 0; wordList, otherwise.
    """
    
    file = open(filename)
    wordList = []
    firstWord = ""
    
    for line in file:
        word = line.strip()
        
        if firstWord == "": # Set the first word if not already set
            firstWord = word
 
        # Check word if same length as the first word and only alphabets
        if len(firstWord) == len(word) and word.isalpha():
            wordList.append(word)
        else:
            return False # Exit if a word is invalid
            
    file.close()
    
    # Return False if no valid words are found
    if len(wordList) == 0:
        return False
    return wordList
    
def choose_word(wordList):
    """
    The function chooses a word randomly from the wordList parameter.
    
    Parameter: 
    wordList: A list of words.
    
    Returns:
    An int representing the index that was chosen at random from the wordList parameter.
    """
    
    if len(wordList) == 0: # Verfiy input is not empty.
        return False
    return random.randint(0, len(wordList)-1)

def update_letters(letters, target, guess):
    """
    The function updates the list 'letters' of 26 elements that represents letters in the 
    alphabet, turning every index to False if the corresponding letter in the user's guess 
    is not in the target.
    
    Parameters:
    letters: A boolean list of Trues (size 26).
    target: A string of the target word.
    guess: A string of the user's guess.
    """
    
    target = target.lower() # Makes sure the checking will be consistent.
    guess = guess.lower()
    
    for letter in guess:
        flagLetter = False # Tracks if the letter is in the target
        
        for correctLetter in target:
            if letter == correctLetter:
                flagLetter = True # Letter found in target
                break
        
        # Update letters if not found in the target, find index, and set letter at that index to False.
        if flagLetter != True: 
            index = ord(letter) - ord("a")
            letters[index] = False

def score_guess(guess, target, words):
    """
    The function scores the user's guess by comparing it to the target word and indicating 
    matches with "*", misplaced letters with "?", and non-matches with "_".
    
    Parameters:
    guess: The user's guess word.
    target: The target word.
    words: A list of valid words.
    
    Returns:
    A string displaying the result of the guess or False if the guess is invalid.
    """
    
    target = target.lower() # Makes sure the checking will be consistent.
    guess = guess.lower()
    
    if len(guess) != len(target):
        return False
    
    # Validates that guess exists in the list of words
    foundWord = False 
    for word in words:
        if word == guess:
            foundWord = True
            break

    if foundWord == False:
        return foundWord
        
    # Builds the result based on the guess and target comparison
    resultList = []
    for i in range(len(target)):
        if guess[i] == target[i]: # Correct letter in the correct position
            resultList.append("*")
        else:
            flagLetter = False
            
            # Check if letter exists elsewhere in the target
            for j in range(len(target)):
                if guess[i] == target[j]:
                    flagLetter = True
                    break
            
            if flagLetter:
                resultList.append("?") # Letter exists but is misplaced
            else:
                resultList.append("_") # Letter does not exist in the target
    
    # Convert the result list to a string
    result = ""
    for r in resultList:
        result += str(r)
    return result