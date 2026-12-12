ranks = ('A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K')
suits = ("Hearts", "Diamonds", "Clubs", "Spades")
cards = []

for suit in suits:
    for rank in ranks:
        card = f"{rank} of {suit}"

        cards.append(f"{rank} of {suit}")


print(len(cards))
print(cards)
