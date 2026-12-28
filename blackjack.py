from cards import new_deck, card_name
from ui import intro, ask_bet, pause

#Backjack rules
def hand_value(hand):
    total = 0
    aces = 0
    for rank, suit in hand:
        if rank == "Ace":
            total += 11
            aces += 1
        elif rank in ("Jack", "Queen", "King"):
            total += 10
        else:
            total += int(rank)
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

def is_soft(hand):
    #ace counting as 11 not 1
    hard_total = hand_value([c for c in hand if c[0] != "Ace"])
    hard_total += sum(1 for c in hand if c[0] == "Ace")
    return hand_value(hand) != hard_total

def show(name, hand):
    cards = ", ".join(card_name(c) for c in hand)
    label = "soft " if is_soft(hand) else ""
    print(f"{name}: {cards} ({label}{hand_value(hand)})\n")

def ask_yes(question):
    return input(f"{question} (y/n): ").strip().lower() == "y"

DECKS = 2
shoe = []
def check_shoe():
    if len(shoe) < 30:
        print("\nShuffling the deck...")
        pause()
        shoe[:] = new_deck(DECKS)

def play_round(chips, bet):
    check_shoe()
    deck = shoe

    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]
    print(f"\n{'-' * 50}\n\nDealer shows: {card_name(dealer[0])}")
    show("You have", player)
    
    insurance = 0
    half = bet // 2
    if dealer[0][0] == "Ace" and half and chips >= bet + half:
        if ask_yes(f"Take insurance for {half} chips?"):
            insurance = half
        print()
    player_natural = hand_value(player) == 21
    dealer_natural = hand_value(dealer) == 21
    if player_natural or dealer_natural:
        if dealer_natural:
            pause()
            show("Dealer has", dealer)
        side = insurance * 2 if dealer_natural else -insurance
        if player_natural and dealer_natural:
            print("You both have blackjack! Push.")
            return side
        if player_natural:
            print("Blackjack! You win!")
            return side + bet * 3 // 2
        print("Dealer has blackjack! You lose.")
        return side - bet
    
    if insurance:
        print("No dealer blackjack. Insurance lost.\n")
        
    spare = chips - bet - insurance
    hands = [[player, bet]]
    i = 0
    while i < len(hands):
        hand, stake = hands[i]
        if len(hand) == 1:
            pause()
            hand.append(deck.pop())
        if len(hands) > 1:
            show(f"Hand {i + 1}", hand)
            if hand[0][0] == "Ace":
                i += 1
                continue
        
        while hand_value(hand) < 21:
            first = len(hand) == 2
            options = {"h": "hit", "s": "stand"}
            if first and spare >= stake:
                options["d"] = "double"
                if len(hands) < 4 and hand_value(hand[:1]) == hand_value(hand[1:]):
                    options["p"] = "split"
            if first and len(hands) == 1:
                options["r"] = "surrender"
            
            menu = ", ".join(f"{key} = {word}" for key, word in options.items())
            choice = input(f"{menu}: ").strip().lower()
            if choice not in options:
                continue
            print()
            if choice == "s":
                break
            if choice == "r":
                print("You surrender and get half your bet back.")
                return - (bet - bet // 2) - insurance
            if choice == "p":
                hands.insert(i + 1, [[hand.pop()], stake])
                spare -= stake
                pause()
                hand.append(deck.pop())
                show(f"Hand {i + 1}", hand)
                if hand[0][0] == "Ace":
                    break
                continue
        
            if choice == "d":
                spare -= stake
                stake *= 2
                hands[i][1] = stake
            pause()
            card = deck.pop()
            hand.append(card)
            print(f"You picked up: {card_name(card)}")
            show("You have", hand)
            if choice == "d":
                break
        
        if hand_value(hand) > 21:
            print("Bust!\n")
        i += 1
    
    if any(hand_value(hand) <= 21 for hand, stake in hands):
        pause()
        show("Dealer", dealer)
        while hand_value(dealer) < 17:
            pause()
            dealer.append(deck.pop())
            show("Dealer", dealer)

    
    net = -insurance
    them = hand_value(dealer)
    
    for number, (hand, stake) in enumerate(hands, 1):
        label = f"Hand {number}: y" if len(hands) > 1 else "Y"
        you = hand_value(hand)
        if you > 21 or (them <= 21 and you < them):
            print(f"{label}ou lose {stake}.")
            net -= stake
        elif them > 21 or you > them:
            print(f"{label}ou win {stake}!")
            net += stake
        else:
            print(f"{label}ou push.")
    
    return net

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
You win if your total is higher than the dealer's,
or if the dealer busts. Equal totals are a draw (a "push").""",

    """Blackjack:
An Ace plus a 10, J, Q, or K as your first two dealt cards (a 21).
It instantly beats any other hand, unless the dealer also has one.""",
    
    """Betting:
Place your bet before the cards are dealt, 5 chips minimum.
A normal win pays 1 to 1.
A Blackjack pays 3 to 2, rounded down.
A push returns your bet, and a loss takes it.""",
    
    """Extra Moves:
Double down: double your bet and take exactly one more card.
Split: turn two cards of equal value into two hands.
(Split aces get one card each)
Surrender: Give up your first two cards, lose half your bet.
Insurance: if the dealer shows an Ace, bet half that 
the dealer has Blackjack. (2 to 1 payoff)"""
]

MIN_BET  = 5

def main(chips):
    intro("Blackjack", RULES)
    start = chips
    rounds = won = lost = 0
    bet = None
    
    while chips >= MIN_BET:
        bet = ask_bet(chips, MIN_BET, bet)
        if bet is None:
            break
        net = play_round(chips, bet)
        chips += net
        rounds += 1
        won += net > 0
        lost += net < 0
        print("-" * 50)
        
    
    if chips < MIN_BET:
        print(f"You have {chips} chips left. You need at least {MIN_BET} to play.")
    
    stats = {"Rounds played": rounds, "Won": won, "Lost": lost,
            "Even": rounds - won - lost, "Chips up/down": f"{chips - start:+}"}
    return chips, stats

if __name__ == "__main__":
    main(100)


"""IDEAS FOR IMPROVEMENT:
press enter to repeat you last bet.
summary that shows hands played, won, lost,
and chips up or down when you leave the table.
some short pauses for the dealer (and player)
tells when reshuffling and has a little pause?

"""