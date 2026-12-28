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

def is_soft(hand):
    #ace counting as 11 not 1
    hard_total = hand_value([c for c in hand if c[0] != "A"])
    hard_total += sum(1 for c in hand if c[0] == "A")
    return hand_value(hand) != hard_total
    
    
#Display
def show(name, hand):
    cards = ", ".join(f"{rank} of {suit}" for rank, suit in hand)
    label = "soft " if is_soft(hand) else ""
    print(f"{name}: {cards} ({label}{hand_value(hand)})\n")


def play_round():
    deck = new_deck()
    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]
    print(f"\nDealer shows: {dealer[0][0]} of {dealer[0][1]}")
    show("You have", player)
    
    player_natural = hand_value(player) == 21
    dealer_natural = hand_value(dealer) == 21
    if player_natural or dealer_natural:
        show("Dealer has", dealer)
        if player_natural and dealer_natural:
            print("You both have blackjack! Push (Draw).")
        elif player_natural:
            print("Blackjack! You win!")
        else:
            print("Dealer has blackjack! You lose.")
        return
    
    while hand_value(player) < 21:
        choice = input("Hit or stand? (h/s): ").strip().lower()
        if choice == "s":
            break
        if choice == "h":
            card = deck.pop()
            player.append(card)
            print(f"\nYou picked up: {card[0]} of {card[1]}")
            show("You have", player)
            
    if hand_value(player) > 21:
        print("Bust! Dealer wins.")
        return
    
    while hand_value(dealer) < 17:
        dealer.append(deck.pop())
    show("Dealer", dealer)
    
    you, them = hand_value(player), hand_value(dealer)
    if them > 21:
        print("Dealer busts, You win!")
    elif you > them:
        print(f"{you} beats {them}, You win!")
    elif you < them:
        print(f"{them} beats {you}, Dealer wins.")
    else:
        print("Push (Draw).")
        

if __name__ == "__main__":  
    print("\n          BLACKJACK\n------------------------------\n")
    if input("Show Rules? (y/n): ").strip().lower() == "y":
        print('\nThe goal is to try and get your hand total as close to 21\nbut without going over ("busting")')
        print("\nCard Values:\n2-10: Face Value\nJack, Queen, King: 10\nAce: 11 (soft) or 1 (hard)")
        print('\nOn your turn you can either "hit" to take another card,\nor "Stand" to keep your total and end your turn.')
        print("\nThe dealer must hit until reaching a soft 17 or higher.")
    while True:
        play_round()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            break

