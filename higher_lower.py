from cards import RANKS, new_deck
from ui import intro

RULES = [
    """Goal:
Guess whether the next card is higher or lower.
Build the longest streak you can.""",
    
    """Card Order:
2 is the lowest and Ace is the highest.
Suits don't matter.""",
    
    """Scoring
A correct guess adds 1 to your streak.
A matching rank is a draw, so your streak stays.
A wrong guess ends the game.""",
]

def name(card):
    rank, suit = card
    return f"{rank} of {suit}"

def play_round():
    deck = new_deck()
    current = deck.pop()
    streak = 0
    
    while True:
        print(f"{'-' * 50}\n\nCurrent card: {name(current)}    Streak: {streak}")
        guess = ""
        while guess not in ("h", "l"):
            guess = input("Higher or lower? (h/l): ").strip().lower()
            
        if not deck:
            deck = new_deck()
        card = deck.pop()
        print(f"\nYou drew: {name(card)}")
        
        difference = RANKS.index(card[0]) - RANKS.index(current[0])
        if difference == 0:
            print("Same rank, it's a draw.")
        elif (difference > 0) == (guess == 'h'):
            print("Correct!")
            streak += 1
        else:
            print(f"Wrong! Final streak: {streak}")
            return
        current = card
        
def main():
    intro("Higher or Lower", RULES)
    while True:
        play_round()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            break
        
if __name__ == "__main__":
    main()