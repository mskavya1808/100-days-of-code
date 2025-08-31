# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary
bids = {}
continue_bidding = True
while continue_bidding :
    name = input("Enter your name:")
    price = int(input("enter how much you want to bid :"))
    bids[name] = price
    should_continue = input("Are there any other persons for bidding if yes type 'yes' or 'no.\n")
    


