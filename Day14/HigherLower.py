import art
import dict
import random


def print_account(account):
    """Prints the account details."""
    name = account["name"]
    profession = account["profession"]
    country = account["country"]
    return f"{name}, a {profession}, from {country}."


# Use IF statement if user is correct 
def check_followers(user_guess,a_followers,b_followers):
    if a_followers > b_followers :
        return user_guess == 'a'
    else:
        return user_guess == 'b'


print("Welcome to the Higher Lower Game!")
print(art.logo)

score = 0
game_should_continue = True
account_b = random.choice(dict.top_100_instagram)

while game_should_continue:
    # get random account from data 
    account_a = account_b
    account_b = random.choice(dict.top_100_instagram)

    if account_a == account_b:
        account_b = random.choice(dict.top_100_instagram)

    print(f" Compare A : {print_account(account_a)}")
    print(art.Vs)
    print(f" Against B : {print_account(account_b)}")
        
    # Ask User Guess
    guess = input("Who has more Followers? Type 'A' or 'B': ").lower()


    # clear the screen between rounds
    print("\033c", end="")
    # Check If User is correct
    # Get Followers count for each account
    a_followers_count = account_a["followers"]
    b_followers_count = account_b["followers"]

    is_correct = check_followers(guess,a_followers_count,b_followers_count)


    # Give User Feedback on thier Guess
    if is_correct:
        score += 1
        print(f"Your Right ! Corrent Score {score}")
    else:
        print(f"Your Wrong ! Corrent Score {score}")
        game_should_continue = False 


    