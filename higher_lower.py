from cards import RANKS, new_deck
from ui import intro, ask_bet

RULES = [
    """Goal:
Guess whether the next card is higher or lower.
Build the longest streak you can.""",
    
    """Card Order:
2 is the lowest and Ace is the highest.
Suits don't matter.""",
    """Betting:
Place your bet to start the pot, 10 chips minimum.
Each correct guess multiplies it, with risky guesses paying more.
A matching rank is a draw, and the pot stays the same.
A wrong guess loses the whole pot.""",
    """Cashing Out:
Enter "c" to cash out and take the pot,
rounded down to whole chips.""",
]

def name(card):
    rank, suit = card
    return f"{rank} of {suit}"

def multiplier(deck, current, guess):
    value = RANKS.index(current[0])
    higher = sum(1 for c in deck if RANKS.index(c[0]) > value)
    lower = sum(1 for c in deck if RANKS.index(c[0]) < value)
    wins = higher if guess == "h" else lower
    return (higher + lower) / wins if wins else 0

def play_round(bet):
    deck = new_deck()
    current = deck.pop()
    pot = bet
    
    while True:
        if not deck:
            deck = new_deck()
        up = multiplier(deck, current, "h")
        down = multiplier(deck, current, "l")
        print(f"{'-' * 50}\n\nCurrent card: {name(current)}    Pot: {int(pot)}")
        print(f"Higher pays x{up:.2f}, lower pays x{down:.2f}")
        
        guess = ""
        while guess not in ("h", "l", "c"):
            guess = input("Higher, lower or cash out? (h/l/c): ").strip().lower()
        if guess == "c":
            return int(pot)

        card = deck.pop()
        print(f"\nYou drew: {name(card)}")
        
        if card[0] == current[0]:
            print("Same rank, it's a draw.")
        elif (RANKS.index(card[0]) > RANKS.index(current[0])) == (guess == "h"):
            print("Correct!")
            pot *= up if guess == "h" else down
        else:
            print("Wrong! You lose the pot.")
            return 0
        
        current = card

MIN_BET = 10
        
def main(chips):
    intro("Higher or Lower", RULES)
    while chips >= MIN_BET:
        bet = ask_bet(chips, MIN_BET)
        chips = chips - bet + play_round(bet)
        
        print(f"Chips: {chips}")
        if chips >= MIN_BET and input(f"\n{'-' * 50}\nPlay again? (y/n): ").strip().lower() != "y":
            return chips

    print(F"You need at least {MIN_BET} chips to play.")
    return chips

if __name__ == "__main__":
    main(100)