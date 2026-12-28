import msvcrt

def ask_bet(chips, minimum):
    while True:
        answer = input(f"\nYou have {chips} chips. Bet (Min {minimum}): ").strip()
        if answer.isdecimal() and minimum <= int(answer) <= chips:
            return int(answer)
        print(f"Enter a whole number, from {minimum} to {chips}.")

def intro(title, rules):
    print(f"\n{title.upper():^50}")
    print("-" * 50 + "\n")
    if input("Show rules? (y/n): ").strip().lower() == "y":
        print(f"Press Enter to print the next sections.\n{'-' * 50}\n")
        for section in rules:
            print(section)
            input("")
        print("-" * 50)
        input("Ready? Press Enter to Start. ")

