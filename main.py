import random, wordleset
from errors import *

class WorldleGame:
    def __init__(self, answer):
        self.answer = answer
    
    @staticmethod
    def FrequencyCount(string) -> dict:
        '''Simple function that returns a dictionary of the frequency of letters in a string'''
        res = {}
        for char in string:
            if char not in res:
                res[char] = 1
            else:
                res[char] += 1
        return res

    def Guess(self, guess) -> str:
        '''Function that uses a WORDLE based mechanism to detect correct and incorrect characters'''
        results = ['🟥' for _ in range(5)]
        letterCounts = self.FrequencyCount(self.answer)
        if len(self.answer) != 5 or len(guess) != 5:
            raise LengthError(f"Error: both guesses must have length of 5. Your lengths were: {len(self.answer)}, {len(guess)}")
        else:
            #first pass - detect correct results
            for idx, char in enumerate(guess):
                if char == self.answer[idx]:
                    results[idx] = '🟩'
                    letterCounts[char] -= 1
            #second pass - detect orange results
            for idx, char in enumerate(guess):
                if results[idx] == '🟥':
                    for innerIdx, innerChar in enumerate(self.answer):
                        
                        if innerChar not in letterCounts.keys():
                            raise ValueError(f"{innerChar} not in letterCounts.")
                        
                        if innerIdx != idx and letterCounts[innerChar] > 0 and innerChar == char:
                            results[idx] = '🟧'
                            letterCounts[char] -= 1
                            break
        return ''.join(results)
    
class WorldleBot:
    def __init__(self, answer):
        self.worldleInstance = WorldleGame()
        self.answer = answer
        with open('wordleset.txt', 'r') as WordleSet:
            self.lines = WordleSet.readlines()
    
    @property
    def answer(self):
        return self._answer
    
    @answer.setter
    def answer(self, value):
        if len(value) != 5:
            raise LengthError("Answer entered into the bot must have a length of 5!")
        elif value not in self.lines:
            raise ValueError("Answer entered must be a valid wordle word!")
        self._answer = value
    
    def DecideBestGuess(self):
        '''The wordle bot will decide the best guess to enter into the wordle game based on a variety of factors.'''