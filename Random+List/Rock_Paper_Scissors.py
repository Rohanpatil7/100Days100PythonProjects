import random

# ASCII Art stored in variables
ROCK = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

PAPER = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

SCISSORS = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
game_img = [ROCK, PAPER, SCISSORS]

your_Choice = int(
    input("What you choose 0 for Rock, 1 for Paper, 2 for Scissors \n"))
if your_Choice >= 0 and your_Choice <= 2:
    print(game_img[your_Choice])

computer_choise = random.randint(0, 2)

print(f"Computer Choose:")
print(game_img[computer_choise])

if your_Choice >= 3 or your_Choice < 0:
    print("You Choose Invalid Option So, You Lose !!")
elif your_Choice == 0 and computer_choise == 2:
    print("You Win !!")
elif computer_choise == 0 and your_Choice == 2:
    print("You Lose !!")
elif computer_choise > your_Choice:
    print("You Lose !!")
elif your_Choice > computer_choise:
    print("You Win !!")
elif your_Choice == computer_choise:
    print("It's A Draw!")
