import random

#The cards
SUITS = ["hearts", "diamonds", "clubs", "spades"]
RANKS = [
    "2", "3", "4", "5", "6", "7", "8", "9",
    "10", "J", "Q", "K", "A"
]

#deck shuffling
def new_deck():
    deck = [(rank, suit) for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck

#Backjack rules
def hand_value(hand):
    total = 0
    aces = 0
    for rank, suit in hand:
        if rank == "A":
            total += 11
            aces += 1
        elif rank in ("J", "Q", "K"):
            total += 10
        else:
            total += int(rank)
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

#Display
def show(name, hand):
    cards = ", ".join(f"{rank} of {suit}" for rank, suit in hand)
    print(f"{name}: {cards} ({hand_value(hand)})")


def play_round():
    deck = new_deck()
    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]
    print(f"\nDealer shows: {dealer[0][0]} of {dealer[0][1]}")
    show("You have", player)
    
    player_natural = hand_value(player) == 21
    dealer_natural = hand_value(dealer) == 21
    if player_natural or dealer_natural:
        show("Dealer", dealer)
        if player_natural and dealer_natural:
            print("Push (Draw).")
        elif player_natural:
            print("Blackjack!")
        else:
            print("Dealer has blackjack.")
        return
    
    while hand_value(player) < 21:
        choice = input("Hit or stand? (h/s): ").strip().lower()
        if choice == "s":
            break
        if choice == "h":
            player.append(deck.pop())
            show("You", player)
            
    if hand_value(player) > 21:
        print("Bust! Dealer wins.")
        return
    
    while hand_value(dealer) < 17:
        dealer.append(deck.pop())
    show("Dealer", dealer)
    
    you, them = hand_value(player), hand_value(dealer)
    if them > 21 or you > them:
        print("You win!")
    elif you < them:
        print("Dealer wins.")
    else:
        print("Push (Draw).")
        

if __name__ == "__main__":
    print("\n          BLACKJACK\n------------------------------")
    while True:
        play_round()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            break