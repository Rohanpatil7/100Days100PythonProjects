if user[0] == 11 and user[1] == 10:
    print("You have a Blackjack! You win!")

elif computer[0] == 11 and computer[1] == 10:
    print("Computer has a Blackjack! Computer wins!")

elif sum(user) > 21:
    if 11 in user:
        user.remove(11)
        user.append(1)
        if sum(user) > 21:
            print("You went over 21! You lose!")
        else:
            get_user_input = input("Type 'y' to get another card, type 'n' to pass: ")
            if get_user_input == 'y':
                user.append(random.choice(cards))
                print(f"Your cards: {user}, current score: {sum(user)}")
                if sum(user) > 21:
                    print("You went over 21! You lose!")
            else:
                print(f"Your final hand: {user}, final score: {sum(user)}")
                print(f"Computer's final hand: {computer}, final score: {sum(computer)}")
                if sum(user) > sum(computer):
                    print("You win!")
                elif sum(user) < sum(computer):
                    print("Computer wins!")
                else:
                    print("It's a draw!")
    if 11 not in user and sum(user) > 21:
        print("You went over 21! You lose!")
        
elif sum(computer) > 21:
    if 11 in computer:
        computer.remove(11)
        computer.append(1)
        if sum(computer) > 21:
            print("Computer went over 21! You win!")
    if 11 not in computer and sum(computer) > 21:
        print("Computer went over 21! You win!")
    else:
        get_user_input = input("Type 'y' to get another card, type 'n' to pass: ")
        if get_user_input == 'y':
            user.append(random.choice(cards))
            print(f"Your cards: {user}, current score: {sum(user)}")
            if sum(user) > 21:
                print("You went over 21! You lose!")
        else:
            print(f"Your final hand: {user}, final score: {sum(user)}")
            print(f"Computer's final hand: {computer}, final score: {sum(computer)}")
            if sum(user) > sum(computer):
                print("You win!")
            elif sum(user) < sum(computer):
                print("Computer wins!")
            else:
                print("It's a draw!")