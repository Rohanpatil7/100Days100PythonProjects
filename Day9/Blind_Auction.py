import assci_art 

print(assci_art.gavel)
print("welcome to the secret auction program.")

# step 4: find out highest bidder

def find_highest_bidder(bid_dict):
    winner = ""
    max_amount = 0

    for bidder in bid_dict:
        bid_amount = bid_dict[bidder]
        # Compare bid in Our Dictinory
        if bid_amount > max_amount:
            max_amount = bid_amount
            winner = bidder

    print(f"The winner is {winner} with the bid of {max_amount}.")


# step 1 : get theier name and price
# step 2 : save the bider and price in dictionary
# step 3 : ask for new bid id 'yes' then get the details and store in dictinory
bid_dict = {}
continue_bidding = True
while continue_bidding:
    bider = input("What is your name?: ")
    bid_value = int(input("Plz Enter Your bid: $ "))
    bid_dict[bider] = bid_value
    should_countinue = input(
        "There Are Any Other Bidder ? Type 'yes' or 'no' \n ").lower()

    if should_countinue == 'no':
        continue_bidding = False
        find_highest_bidder(bid_dict)
    elif should_countinue == 'yes':
        print("\n" * 200)
