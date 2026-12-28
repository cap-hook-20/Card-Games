from cards import new_deck
from ui import intro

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
    print(f"{'-' * 50}\n\nDealer shows: {dealer[0][0]} of {dealer[0][1]}")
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

RULES = [
    """The Goal:
Beat the dealer by getting closer to 21 without going over.""",

    """Card Values:
2-10: face value.
Jack, Queen, King: 10.
Ace: 11 or 1, whichever helps your hand more.
A "Soft" hand has an ace counting as 11.""",

    """Your Turn:
"Hit" to take another card, or "stand" to keep your total.
If you go over 21, you bust and lose straight away.""",

    """Dealer:
The dealer draws until reaching 17 or higher,
and stands on a soft 17.""",

    """Winning:
You win if your total is higher then the dealer's,
or if the dealer busts. Equal totals are a draw (a "push").""",

    """Blackjack:
An Ace plus a 10, J, Q, or K as you first two dealt cards (a 21).
It instantly beats any other hand, unless the dealer also has on.""",
]


def main():
    intro("Blackjack", RULES)
    while True:
        play_round()
        if input(f"\n{'-' * 50}\nPlay again? (y/n): ").strip().lower() != "y":
            break

if __name__ == "__main__":
    main()
