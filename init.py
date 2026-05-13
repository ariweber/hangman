import random 

def cooich_random_word(words):
    return random.choice(words)


def bulit_maskend_word(random_word):
    maskend_word = ""
    for letter in random_word:
        maskend_word +="# "
    return maskend_word

def display_game_state(attempts, maskend_word):
    print (f"Guess the letters of the word {maskend_word}/nYou have more left{attempts} attempts")
    



