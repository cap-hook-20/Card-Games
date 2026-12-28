import blackjack
import higher_lower
from ui import show_summary

chips = 100

while True:
    choice = input(f"\nGame Selector\n{'-' * 50}\n Q) Quit\n 1) Blackjack\n 2) Higher or Lower\n\nInput: ").strip().lower()
    if choice == "1":
        chips, stats = blackjack.main(chips)
        show_summary("Blackjack", stats)
    elif choice == "2":
        chips, stats = higher_lower.main(chips)
        show_summary("Higher or Lower", stats)
    elif choice == "q":
        break