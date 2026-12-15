
import random


# Class to create card objects with their suits and ranks and assigning them their corresponding values
class Card:
    def __init__(self, number, suit):
        self.number = number
        self.suit = suit

    def __str__(self):
        return f"{self.number} of {self.suit}"

    def value(self):
        if self.number == "J" or self.number == "K" or self.number == "Q":
            return 10
        elif self.number == "A":
            return 11
        else:
            return int(self.number)


class Shoe:
    def __init__(self):
        self.cards = []
        self.makeShoe()

    def makeShoe(self):
        numbers = ["J", "K", "Q", "A"]
        for n in range(2, 11):
            numbers.append(n)

        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

        for i in range(6):
            for num in numbers:
                for s in suits:
                    self.cards.append(Card(num, s))

        random.shuffle(self.cards)

    # Got the shuffle function from here:
    # https://pythonguides.com/shuffle-a-list-in-python/

    def draw(self):
        if len(self.cards) < 100:
            self.cards = []
            self.makeShoe()

        card = self.cards.pop(0)
        return card


class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card):
        self.cards.append(card)

    def total(self):
        total = 0
        aces = 0

        for c in self.cards:
            if c.number == "A":
                aces += 1
                total += 11
            else:
                total += c.value()

        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total

    def bust(self):
        return self.total() > 21

    def show_hand(self):
        for c in self.cards:
            print(f"{c.number} of {c.suit}")

        print(f"Total: {self.total()}")


class Main:
    def __init__(self):
        self.shoe = Shoe()
        self.winnings = 0

    def dealStartingHand(self):
        player = Hand()
        dealer = Hand()

        for i in range(2):
            player.add(self.shoe.draw())
            dealer.add(self.shoe.draw())

        return player, dealer

    def dealersTurn(self, dealer):
        while dealer.total() <= 16:
            dealer.add(self.shoe.draw())

    def winner(self, player, dealer):
        if player.bust():
            return "You lost."
        elif dealer.bust():
            return "You won!"
        elif player.total() > dealer.total():
            return "You won!"
        elif dealer.total() > player.total():
            return "You lost."
        else:
            return "Draw"

    def manualPlay(self):
        print("Manual Mode")

        while True:
            player, dealer = self.dealStartingHand()

            print("Player's hand:")
            player.show_hand()

            print(f"Dealer is showing {dealer.cards[0]}")

            choice = ""

            while True:
                if player.bust():
                    print("You have a bust!")
                    break

                if player.total() == 21:
                    print("You got exactly 21!")
                    break

                choice = input(
                    "Would you like to hit or stand? Type stop to quit: "
                ).lower()

                if choice == "stop":
                    print(f"Thank you for playing! Your winnings: ${self.winnings}")
                    return

                elif choice == "hit":
                    player.add(self.shoe.draw())
                    print("Your hand:")
                    player.show_hand()

                elif choice == "stand":
                    break

                else:
                    print("Please enter a valid response.")

            if not player.bust():
                self.dealersTurn(dealer)

                print("Dealer hand:")
                dealer.show_hand()

            result = self.winner(player, dealer)
            print(result)

            if result == "You won!":
                self.winnings += 1
                print("You won a dollar!")

            elif result == "You lost.":
                self.winnings -= 1
                print("You lost a dollar.")

            else:
                print("No money won or lost.")

            print(f"Your winnings so far: ${self.winnings}")

            playAgain = input("Would you like to play again? y/n: ").lower()

            if playAgain == "n":
                print(
                    f"Thank you for playing! Your total winnings are ${self.winnings}"
                )
                break
game = Main()
game.manualPlay()

