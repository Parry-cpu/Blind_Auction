bids_values = {}
should_continue = True

#Function to find the highiest bidder
def find_the_highest_bidder(bidding_dictionary):
    winner = ""
    highiest_bid = 0

    #Can use the max() function
    max(bidding_dictionary)

    #For loop to get higheiest value and bidder name
    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount> highiest_bid:
            highiest_bid = bid_amount
            winner = bidder

    print(f"The winner is {winner} with a bid of ${highiest_bid}")

while should_continue:
    name = input("Welcome to the secret auction program\nWhat is your name?: ")
    bid = int(input("What is your bid?: "))
    check = input("Are there any other bidders? Type 'yes' or 'no'" ).lower() 
    
    
    bids_values[name] = bid

    if check == "yes":
        print("\n"*20)
    elif check == "no":
        should_continue = False
        find_the_highest_bidder(bids_values)
    else:
        print("Please print either 'yes' or 'no")

    
    

    

