import random, wordleset

def guess(guessword: str, word: list) -> dict:
    if len(guessword) != len(word):
        return 'Invalid'
    
    returnal_array = []
    map_of_chars = {char: guessword.count(char) for char in guessword}
    print(map_of_chars)
    
    for h, i in enumerate(word):
        if i == guessword[h]:
            if map_of_chars[word[h]] <= 0:
                for k, l in enumerate(word):
                    if l != guessword[k] and l in guessword:
                        returnal_array[k] = '🟥'
                        break
            returnal_array.append('🟩')
                        
            print(map_of_chars[word[h]])
        elif i != guessword[h] and i in guessword:
            if map_of_chars[word[h]] > 0:
                map_of_chars[word[h]] -= 1
                returnal_array.append('🟧')
            else:
                print(map_of_chars[guessword[h]])
                returnal_array.append('🟥')
        else:
            returnal_array.append('🟥')
        
    print(guessword)
    return {word : ''.join(returnal_array)}
    
def choose_random():
    return random.choice(wordleset.wordle_options)

def reduce_choices(word: dict, choices: list):
    print(word.items())


    
x = choose_random()
while True:
    guess_one = guess(x, input('Enter the word you think it is (it has to be in the wordset):\n'))
    if guess_one == 'Invalid':
        print('Invalid word, either in terms of length or validity')
        break
    print(guess_one)