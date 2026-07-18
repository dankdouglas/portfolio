import random

def display_board():
    print(HANGMAN[cur_try])
    print("Guessed letters ",used_letters)
    print("so far word is\n",word_so_far)

def get_guess(message):
    while True:
        temp=input(message)
        if temp.isalpha():
            if len(temp) == 1:
                temp = temp.lower()
                if temp not in used_letters:
                    used_letters.append(temp)
                    return temp
            print(temp)
        print("non valid input")


HANGMAN =(
"""
_______
|     |
|
|
|
|
|
---------
""",
"""
_______
|     |
|     O
|
|
|
|
---------
""",
"""
_______
|     |
|     O
|     |
|
|
|
---------
""",
"""
_______
|     |
|     O
|     |
|    / 
|
|
---------
""",
"""
_______
|     |
|     O
|     |
|    / \\
|
|
---------
""",
"""
_______
|     |
|     O
|    /|
|    / \\
|
|
---------
""",
"""
_______
|     |
|     O
|    /|\\
|    / \\
|
|
---------
"""

)


WORDBANK=["python,float"]
MAXTRYS = len(HANGMAN)-1

play_over = "y"
while play_over == "y":

    word = random.choice(WORDBANK)
    word_so_far ="?"*len(word)
    cur_try = 0
    used_letters = []

    print("Welcome To DangleDude!")
    while (cur_try < MAXTRYS) and (word_so_far != word):
        display_board()
        guess = get_guess("pick a letter")

        if guess in word:
            print("Yes!", guess, "is in the word!")
            new_word = ""
            for i in range(len(word)):
                if guess == word[i]:
                    new_word+=guess
                else:
                    new_word+=word_so_far[i]
            word_so_far = new_word
        else:
            print("sorry", guess, "isn't in the word!")
            cur_try += 1
    print(HANGMAN[cur_try])
    if cur_try == MAXTRYS:
        print("you lose")
    else:
        print("you guessed it!")
    print(word)

    play_over = input("play again? y/n")
