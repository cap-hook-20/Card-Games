from cards import RANKS

def evaluate(hand):
    values = sorted(RANKS.index(rank) for rank, suit in hand)
    counts = sorted((values.count(v) for v in set(values)), reverse=True)
    flush = len({suit for rank, suit in hand}) == 1
    wheel = values == [0, 1, 2, 3, 12] #A, 2, 3, 4, 5
    straight = len(set(values)) == 5 and (values[4] - values[0] == 4 or wheel)
    
    if straight and flush:
        return "Royal Flush" if values[0] == RANKS.index("10") else "Straight Flush"
    if counts[0] == 4:
        return "Four of a Kind"
    if counts == [3, 2]:
        return "Full House"
    if flush:
        return "Flush"
    if straight:
        return "Straight"
    if counts[0] == 3:
        return "Three of a Kind"
    if counts == [2, 2, 1]:
        return "Two Pair"
    if counts[0] == 2:
        pair = next(v for v in values if values.count(v) == 2)
        return "Jacks or Better" if pair >= RANKS.index("Jack") else "Low Pair"
    return "High Card"