import random
import Word_list
from Hangman_art import STAGES, LOGO


lives = 5

print(LOGO)

choosen_word = random.choice(Word_list.WORDS)
print(choosen_word)


placeholder = " "
word_lenght = len(choosen_word)
for position in range(word_lenght):
    placeholder += "_"
print("Word To Guess: " + placeholder)


game_over = False
correct_letter = []

while not game_over:
    print(f"****************{lives} / 6******************")
    guess = input("Guess The letter : ").lower()

    if guess in correct_letter:
        print(f"You Already Guess This Leter {guess} !!")

    display = ""
    for letter in choosen_word:
        if letter == guess:
            correct_letter.append(letter)
            display += letter
        elif letter in correct_letter:
            display += letter
        elif letter not in choosen_word:
            lives -= 1
        else:
            display += "_"

    print("Word To Guess:" + display)

    if letter not in choosen_word:
        lives -= 1
        print(f"You Guessed Wrong letter '{guess}', You Lose 1 Life.")

        if lives == 0:
            game_over = True
            print(f" It Was {guess} ! You Lose")

    if "-" not in display:
        game_over = True
        print("************You Win************")

    print(STAGES[lives])

