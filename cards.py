import random

SYMBOLS = {"hearts": "♥", "diamonds": "♦", "clubs": "♣", "spades": "♠"}
def card_name(card):
    rank, suit = card
    short = rank if rank == "10" else rank[0]
    return f"{short}{SYMBOLS[suit]}"
# The cards
SUITS = ["hearts", "diamonds", "clubs", "spades"]
RANKS = [
    "2", "3", "4", "5", "6", "7", "8", "9",
    "10", "Jack", "Queen", "King", "Ace"
]

# Deck shuffling
def new_deck(decks=1):
    deck = [(rank, suit) for _ in range(decks) for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck