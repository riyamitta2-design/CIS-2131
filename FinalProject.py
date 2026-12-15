import random
import copy # Got the deepcopy function from here: https://docs.python.org/3/library/copy.html
import pprint # Got the pretty printer function from here: https://pythonguides.com/python-pretty-print-dictionary/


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

#Class to create shoes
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

#Class for hand objects(lists of cards)
class Hand:
    def __init__(self):
        self.cards = []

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
            player.cards.append(self.shoe.draw())
            dealer.cards.append(self.shoe.draw())

        return player, dealer

    def dealersTurn(self, dealer):
        while dealer.total() <= 16:
            dealer.cards.append(self.shoe.draw())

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
                    player.cards.append(self.shoe.draw())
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

    def simulateRound(self, player, dealer):
        choice = random.choice(["hit", "stand"]) #Got the random choice function from here: https://www.geeksforgeeks.org/python/python-select-random-value-from-a-list/
        first_choice = choice

        while choice == "hit" and player.total() < 21:
            player.cards.append(self.shoe.draw())
            if player.total() >= 21:
                break
            choice = random.choice(["hit", "stand"])

        if not player.bust():
            self.dealersTurn(dealer)

        return self.winner(player, dealer), first_choice

    def simulationPlay(self):
        results = {}
        for player_total in range(4, 22):
            results[player_total] = {}

            for dealer_card in range(2, 12):
                results[player_total][dealer_card] = {"hit_hands": 0, "hit_wins": 0, "hit_losses": 0, "hit_draws": 0, "stand_hands": 0, "stand_wins": 0, "stand_losses": 0, "stand_draws": 0}

        for i in range(100000):
            player, dealer = self.dealStartingHand()
            player_total = player.total()
            dealer_card = dealer.cards[0].value()
            result, first_choice = self.simulateRound(player, dealer)
            entry = results[player_total][dealer_card]
            entry[first_choice + "_hands"] += 1

            if result == "You won!":
                entry[first_choice + "_wins"] += 1

            elif result == "You lost.":
                entry[first_choice + "_losses"] += 1

            else:
                entry[first_choice + "_draws"] += 1

        win_rates = {}

        for player_total in results:
            win_rates[player_total] = {}
            for dealer_card in results[player_total]:
                data = results[player_total][dealer_card]
                if data["hit_hands"] > 0:
                    hit_rate = round((data["hit_wins"] / data["hit_hands"]) * 100, 2)
                else:
                    hit_rate = "No hits"

                if data["stand_hands"] > 0:
                    stand_rate = round((data["stand_wins"] / data["stand_hands"]) * 100, 2)
                else:
                    stand_rate = "No stands"

                win_rates[player_total][dealer_card] = {"hit_win_rate": hit_rate, "stand_win_rate": stand_rate}

        pprint.pprint(win_rates, indent=4)


game = Main()

choice = input("Would you like to play manually or run a simulation? manual/simulation")

if choice.lower() == "manual":
    game.manualPlay()

elif choice.lower() == "simulation":
    game.simulationPlay()