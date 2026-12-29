import random, wordleset

def guess(word: str, guessword: list) -> dict:
    if len(guessword) != len(word) or ((guessword not in wordleset.all_possibilities) and (guessword not in wordleset.wordle_options)):
        return 'Invalid'
    
    returnal_array = []
    blacklisted_indexes = []
    for i, j in enumerate(guessword):
        if j == word[i]:
            returnal_array.append('🟩')
            blacklisted_indexes.append(i)
        elif j != word[i] and j in word:
            for k,l in enumerate(word):
                if j == l and k not in blacklisted_indexes:
                    returnal_array.append('🟨')
                    blacklisted_indexes.append(k)
                    break
            if i >= len(returnal_array):
                returnal_array.append('🟥')
        else:
            returnal_array.append('🟥')
    return {guessword : ''.join(returnal_array)}
    
def choose_random():
    return random.choice(wordleset.wordle_options)

def find_word_value(word):
    result = 0
    dupe_count = (len(word) - len(set(word)))
    penalty = 1 - (0.15) * dupe_count
    for char in word:
        result += wordleset.letter_frequencies[char]
    return round((result/len(word)-penalty) * penalty, 3)
   

def reduce_choices(word: dict, choices: list):
    print(word[w])
    
    print((lambda x, y: x))
    
num = [0, None]
for i in wordleset.wordle_options:
    wordvalue = find_word_value(i)
    if wordvalue > num[0]:
        num[0] = wordvalue
        num[1] = i
print(num)

w = input('yeah')
x = choose_random()
y = guess(x, w)
reduce_choices(y, [None])
#while True:
#    input1 = input('Enter the word you think it is (it has to be in the wordset):\n')
#    guess_one = guess(x, input1)
#    if guess_one == 'Invalid':
#        print('Invalid word, either in terms of length or validity')
#        break
#    print(guess_one, find_word_value(input1))