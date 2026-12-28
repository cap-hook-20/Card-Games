import msvcrt

def intro(title, rules):
    print(f"\n{title.upper():^50}")
    print("-" * 50 + "\n")
    if input("Show rules? (y/n): ").strip().lower() == "y":
        print("Press Enter to print the next sections.\n")
        for section in rules:
            print(section)
            input("")
        print("-" * 50)
        input("Ready? Press Enter to deal. ")

