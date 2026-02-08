"""
Deal Cards
Ethan Swearingen
Deal the user a random hand of cards
02/08/2026
"""

import random
rank = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
suit = ["c", "h", "s", "d"]
number = int(input("How many cards would you like in your hand? "))

hand = []

while number > 0:
    r = random.choice(rank)
    s = random.choice(suit)
    card = r + s
    if card not in hand:
        hand.append(card)
        number = number - 1
print(hand)

