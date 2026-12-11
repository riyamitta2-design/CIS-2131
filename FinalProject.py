import random


# Class to create card objects with their suits and ranks and assigning them their corresponding values
class Card:
    def __init__(self, number, suit):
        self.number = number
        self.suit = suit
    def __str__(self):
        return f"{self.number} of {self.suit}"
    def value(self):
        if self.number == "J" or self.number=="K" or self.number=="Q":
            return 10
        elif self.number =="A":
            return 11
        else:
            return int(self.number)

class Shoe:
    def __init__(self):
        self.cards = []
        self.makeShoe()
    def makeShoe(self):
        numbers = ["J","K","Q","A"]
        for n in range (2,11):
            numbers.add(n)

        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        for i in range(6):
            for num in numbers:
                for s in suits:
                    self.cards.add(Card(num, s))
#Got the shuffle function from here - https://pythonguides.com/shuffle-a-list-in-python/
        random.shuffle(self.cards)
    def draw(self):
        if len(self.cards)<100:
            self.makeShoe()
        card = self.cards[0]
        self.cards.remove(0)