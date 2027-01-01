from errors import *
from constants import *
with open('wordleset.txt', 'r') as WordLines:
    lines = [word.strip() for word in WordLines.readlines()]

class LetterStack:
    def __init__(self, stack : list[str] | None = None):
        self.stack = stack if stack is not None else []
    
    def PushToStack(self, toPush : str):
        if not isinstance(toPush, str): raise TypeError("Data pushed must be of type string")
        elif len(toPush) != 1: raise LengthError("Cannot push multicharacter to stack")
        
        if len(self.stack) < 5:
            self.stack.append(toPush)
        else:
            raise LengthError("Cannot push more than 5 items to stack.")
        
    def PopFromStack(self):
        if len(self.stack) > 0:
            self.stack.pop()
        else:
            raise LengthError("Cannot pop from empty stack")
        
    def EvaluateLetters(self, repeatedLetterSensitivity : int = 2):
        '''Function to calculate the value of the current stack. Useful for finding the best word. Does not consider whether the word is valid or not'''
        value = 0
        for char in self.stack:
            value += LETTER_FREQUENCIES[char]
        doubleLettersCount = len(self.stack) - len(set(self.stack))
        value -= doubleLettersCount * repeatedLetterSensitivity
        return value
    
    def ValidateStack(self, dataSetLength : int = 14855):
        '''Checks if the letters are a word or are able to form a word.'''
        if not self.stack:
            raise TypeError("Cannot validate on empty stack")
        
        startRange = LETTER_INDEXES[self.stack[0]]
        endRange = LETTER_INDEXES[chr(ord(self.stack[0]) + 1)] % (dataSetLength + 1)
        for word in lines[startRange:endRange]:
            if word.startswith(''.join(self.stack)):
                return True
        return False
        
class WorldleGame:
    def __init__(self, answer : str | None = None):
        self.answer = answer
        self.letterStack = LetterStack()
        self.blacklistedChars = []
    
    @staticmethod
    def FrequencyCount(string : str) -> dict:
        '''Simple function that returns a dictionary of the frequency of letters in a string'''
        res = {}
        for char in string:
            if char not in res:
                res[char] = 1
            else:
                res[char] += 1
        return res

    def Guess(self, guess : str) -> str:
        '''Function that uses a WORDLE based mechanism to detect correct and incorrect characters'''
        results = ['🟥' for _ in range(5)]
        if not self.answer:
            raise ValueError("Self.answer must have a value")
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
    def __init__(self, answer : str):
        self.worldleInstance = WorldleGame()
        self.answer = answer
    
    @property
    def answer(self):
        return self._answer
    
    @answer.setter
    def answer(self, value : str):
        if len(value) != 5:
            raise LengthError("Answer entered into the bot must have a length of 5!")
        elif value not in lines:
            raise ValueError("Answer entered must be a valid wordle word!")
        self._answer = value
    
    def DecideBestGuess(self):
        '''The wordle bot will decide the best guess to enter into the wordle game based on a variety of factors.'''
        maxFreq = 0
        for character, frequency in LETTER_FREQUENCIES.items():
            if frequency > maxFreq:
                maxFreq = frequency