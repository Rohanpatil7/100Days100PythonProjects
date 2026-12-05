import random
import Word_list
from Hangman_art import STAGES, LOGO


lives = 5

print(LOGO)

choosen_word = random.choice(Word_list.WORDS)
placeholder = ""
word_lenght = len(choosen_word)
for position in range(word_lenght):
    placeholder += "_"
print("Word To Guess: " + placeholder)


game_over = False
correct_letter = []

while not game_over:
    print(f"****************{lives} / 5******************")
    guess = input("Guess The letter : ").lower()

    if guess in correct_letter:
        print(f"You Already Guess This Leter {guess} !!")
    elif guess not in choosen_word:
        lives -= 1
        print(f"You Guessed Wrong letter '{guess}', You Lose 1 Life.")
    else:
        correct_letter.append(guess)

    display = ""
    for letter in choosen_word:
        if letter in correct_letter:
            display += letter
        else:
            display += "_"
    print("Word To Guess:" + display)

    if lives == 0:
        game_over = True
        print(f" It Was {choosen_word} ! You Lose")

    if "_" not in display:
        game_over = True
        print("************You Win************")

    print(STAGES[lives])

