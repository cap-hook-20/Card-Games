import msvcrt
import time

def pause():
    time.sleep(0.6)

def ask_bet(chips, minimum, last_bet=None):
    repeat = last_bet is not None and minimum <= last_bet <= chips
    hint = f", Enter = {last_bet}" if repeat else ""
    print(f"\nYou have {chips} chips.")
    while True:
        answer = input(f"Enter your bet, or 'Q' to leave table (Min {minimum}{hint}): ").strip()
        if answer == "q":
            return None
        if answer == "" and repeat:
            return last_bet
        if answer.isdecimal() and minimum <= int(answer) <= chips:
            return int(answer)
        print(f"Enter a whole number from {minimum} to {chips}, or 'Q' to quit.")

def show_summary(title, stats):
    print(f"\n{title} Summary:\n{'-' * 50}")
    for label, value in stats.items():
        print(f" {label}: {value}")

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
