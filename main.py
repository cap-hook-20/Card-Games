import blackjack
import higher_lower

chips = 100

while True:
    choice = input(f"\nGame Selector\n{'-' * 50}\n Q) Quit\n 1) Blackjack\n 2) Higher or Lower\n\nInput: ").strip().lower()
    if choice == "1":
        chips = blackjack.main(chips)
    elif choice == "2":
        chips = higher_lower.main(chips)
    elif choice == "q":
        break