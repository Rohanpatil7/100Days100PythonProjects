import random
import art

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5


def check_ans(guess,the_number,turns):
    if guess > the_number:
        print("Too High")
        return turns - 1
    elif guess < the_number:
        print("Too Low")
        return turns - 1
    else:
        print(f"your guess is CORRECT {guess} , YOU WIN !!")  
        return turns


def set_difficulty_level():
    level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

    if level == 'easy':
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS


def guessgame():

    print(art.logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    the_number = random.randint(1,100)

    turns = set_difficulty_level()
   

    guess = 0
    while guess != the_number:
        print(f"You {turns} attempts Remaining to guess the number")
        guess = int(input("Make a guess: " ))

        turns = check_ans(guess=guess,the_number=the_number,turns=turns)
        if turns == 0:
            print("You've run out of guesses, you lose.")
            return
        elif guess != the_number:
            print("Guess again.")

guessgame()

        


