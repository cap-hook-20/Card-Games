import blackjack

while True:
    choice = input("\n1) Blackjack q) Quit: ").strip().lower()
    if choice == "1":
        blackjack.main()
    elif choice == "q":
        break