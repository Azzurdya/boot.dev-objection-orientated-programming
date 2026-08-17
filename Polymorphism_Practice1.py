SUITS = ["Clubs", "Diamonds", "Hearts", "Spades"]

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]


class Card:
    RANKS = [
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10",
        "Jack",
        "Queen",
        "King",
        "Ace",
    ]
    SUITS = ["Clubs", "Diamonds", "Hearts", "Spades"]

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __eq__(self, Card):
        if self.rank == Card.rank and self.suit == Card.suit:
            return True
        return False

    def __lt__(self, Card):
        card1 = RANKS.index(self.rank)
        card2 = RANKS.index(Card.rank)
        if card1 < card2:
            return True
        elif card1 == card2:
            card1 = SUITS.index(self.suit)
            card2 = SUITS.index(Card.suit)
            if card1 < card2:
                return True
        return False

    def __gt__(self, Card):
        card1 = RANKS.index(self.rank)
        card2 = RANKS.index(Card.rank)
        if card1 > card2:
            return True
        elif card1 == card2:
            card1 = SUITS.index(self.suit)
            card2 = SUITS.index(Card.suit)
            if card1 > card2:
                return True
        return False

    # don't touch below this line

    def __str__(self):
        return f"{self.rank} of {self.suit}"
