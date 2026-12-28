from cards import new_deck, card_name
from poker_hands import evaluate
from ui import intro, ask_bet, pause

MIN_BET = 5

PAYOUTS = {
    "Royal Flush": 250,
    "Straight Flush": 50,
    "Four of a Kind": 25,
    "Full House": 9,
    "Flush": 6,
    "Straight": 4,
    "Three of a Kind": 3,
    "Two Pair": 2,
    "Jacks or Better": 1,
}

RULES = [
    """Goal:
Make the best five card poker hand you can.""",

    """Your Turn:
You are dealt five cards. Type the positions of the ones
to keep, such as 1 3 4. The rest are replaced once.
Press Enter on its own to replace all five.""",

    "Payouts:\n"
    + "\n".join(f"{hand}: {pays}" for hand, pays in PAYOUTS.items()),
    
    """Jacks or Better:
A pair only pays if it is Jacks, Queens, Kings or Aces.""",
]

def show(hand):
    print("   ".join(f"{i}) {card_name(card)}" for i, card in enumerate(hand, 1)))
    
def ask_holds():
    while True:
        answer = input("\nHold which cards? (e.g. 1 2 4): ").replace(" ", "")
        if all(ch in "12345" for ch in answer):
            return {int(ch) - 1 for ch in answer}
        print("Use the numbers 1 to 5.")

def play_round():
    deck = new_deck()
    hand = [deck.pop() for _ in range(5)]
    print(f"\n{'-' * 50}\n")
    show(hand)
    
    holds = ask_holds()
    hand = [card if i in holds else deck.pop() for i, card in enumerate(hand)]
    print()
    pause()
    show(hand)
    
    result = evaluate(hand)
    pause()
    print(f"\n{result}!" if result in PAYOUTS else "\nNo win.")
    return result

def main(chips):
    intro("Video Poker", RULES)
    start = chips
    rounds = won = 0
    best = None
    bet = None
    
    while chips >= MIN_BET:
        bet = ask_bet(chips, MIN_BET, bet)
        if bet is None:
            break
        result = play_round()
        returned = bet * PAYOUTS.get(result, 0)
        chips += returned - bet
        rounds += 1
        
        if returned:
            won += 1
            print(f"You get {returned} chips back.")
            if best is None or PAYOUTS[result] > PAYOUTS[best]:
                best = result
        else:
            print(f"You lose {bet}.")
        print("-" * 50)
        
    if chips < MIN_BET:
        print(f"\nYou have {chips} chips left. You need at least {MIN_BET} to play.")
        
    stats = {"Hands played": rounds, "Paying hands": won,
            "Best hand": best or "None", "Chips up/down": f"{chips - start:+}"}
    return chips, stats

if __name__ == "__main__":
    main(100)
