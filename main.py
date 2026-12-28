import blackjack
import higher_lower

while True:
    choice = input(f"Game Selector\n{'-' * 50}\n Q) Quit\n 1) Blackjack\n 2) Higher or Lower\n\nInput: ").strip().lower()
    if choice == "1":
        blackjack.main()
    elif choice == "2":
        higher_lower.main()
    elif choice == "q":
        break