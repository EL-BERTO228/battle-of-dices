import random
import math
from math import sqrt

def scrambleword(word):
    word_list = random.sample(word,len(word))
    random.shuffle(word_list)
    my_string = "".join(word_list)

    return my_string

def main():
    words = ["python", "computer", "Allah"]
    chosen_word = random.choice(words)
    scrambled = scrambleword(chosen_word)
    atempts = 0
    nb_atempts = math.ceil(math.sqrt(len(chosen_word)) + 1)
    print(f"scrambled: {scrambled}")

    print("you got 4 atempts")

    
                
    while(atempts<=nb_atempts):
        user = str(input("Enter the word: "))
        
        if user == chosen_word:
            print(f"Correct! youve guessed it with {atempts + 1} atempts")
            break
        if atempts == nb_atempts:
            print("zammer")
            break
        else:
            print(f"Wrong try again, attempt #{atempts + 1}")
            atempts+=1

    

main()

    
