from cards import RANKS, new_deck, card_name
from ui import intro, ask_bet, pause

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

def multiplier(deck, current, guess):
    value = RANKS.index(current[0])
    higher = sum(1 for c in deck if RANKS.index(c[0]) > value)
    lower = sum(1 for c in deck if RANKS.index(c[0]) < value)
    wins = higher if guess == "h" else lower
    return (higher + lower) / wins if wins else 0

shoe = []
def check_shoe():
    if len(shoe) < 10:
        print("\nShuffling the deck...")
        pause()
        shoe[:] = new_deck()

def play_round(bet):
    check_shoe()
    current = shoe.pop()
    pot = bet
    streak = 0
    guessed = False
    
    while True:
        check_shoe()
        up = multiplier(shoe, current, "h")
        down = multiplier(shoe, current, "l")
        print(f"\n{'-' * 50}\n\nCurrent card: {card_name(current)}            Pot: {int(pot)}")
        print(f"Higher pays x{up:.2f}, lower pays x{down:.2f}")
        
        options = {}
        if up:
            options["h"] = "higher"
        if down:
            options["l"] = "lower"
        if guessed:
            options["c"] = "cash out"
        menu = ", ".join(f"{key} = {word}" for key, word in options.items())
        
        guess = ""
        while guess not in options:
            guess = input(f"{menu}: ").strip().lower()
        
        print()
        if guess == "c":
            print(f"You cash out {int(pot)} chips.")
            return int(pot), streak

        pause()
        guessed = True
        card = shoe.pop()
        print(f"You drew: {card_name(card)}")
        
        if card[0] == current[0]:
            print("Same rank, it's a draw.")
        elif (RANKS.index(card[0]) > RANKS.index(current[0])) == (guess == "h"):
            print("Correct!")
            pot *= up if guess == "h" else down
            streak += 1
        else:
            print("Wrong! You lose the pot.")
            return 0, streak
        
        current = card



MIN_BET = 10
        
def main(chips):
    intro("Higher or Lower", RULES)
    start = chips
    games = best = 0
    bet = None
    
    while chips >= MIN_BET:
        bet = ask_bet(chips, MIN_BET, bet)
        if bet is None:
            break
        payout, streak = play_round(bet)
        chips += payout - bet
        games += 1
        best = max(best, streak)
        print("-" * 50)
        
    if chips < MIN_BET:
        print(F"You have {chips} chips left. You need at least {MIN_BET} to play.")
    
    stats = {"Games played": games, "Best winning streak": best,
            "Chips up/down": f"{chips - start:+}"}
    return chips, stats

if __name__ == "__main__":
    main(100)