import random


# didn't 'work' if you need a reminder remove self.shuffle_deck() in create deck
class DeckOfCards:
    SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
    RANKS = [
        "Ace",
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
    ]

    def __init__(self):
        self.__cards = []
        self.create_deck()

    def create_deck(self):
        card = ()
        deck = []
        for s in self.SUITS:
            for r in self.RANKS:
                card = card + (r,)
                card = card + (s,)
                deck.append(card)
                card = ()
        self.__cards = deck
        self.shuffle_deck()

    def shuffle_deck(self):
        self.__cards = random.sample(self.__cards, k=len(self.__cards))

    def deal_card(self):
        if len(self.__cards) <= 0:
            return None
        deck = self.__cards
        top_card = deck[0]
        deck.pop(0)
        return top_card

    # don't touch below this line

    def __str__(self):
        return f"The deck has {len(self.__cards)} cards"


"""a = DeckOfCards()
a.shuffle_deck()
print(a.deal_card())
print(a.deal_card())
print(a.deal_card())
print(a.deal_card())
a.shuffle_deck()
print(a.deal_card())
print(a.deal_card())
print(a.deal_card())
print(a.deal_card())
a.create_deck()
print(a.deal_card())
print(a.deal_card())
print(a.deal_card())
print(a.deal_card())
"""
