import random
from game import Game
from util import *

JOKER = "\U0001f0cf"
SUITS = ["\U00002663", "\U00002660", "\U00002764", "\U00002666"]
NUMBERS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
FACES = set(["J", "Q", "K"])
DECK = []
GAME_END_SLEEP_TIME = 4

for suit in SUITS:
    for number in NUMBERS:
        DECK.append("|" + suit + " " + number + "|")

class Blackjack(Game):
    def __init__(self, casino, player):
        super().__init__(casino, player)
        self.deck = []
        self.dealers_hand = []
        self.players_hand = []
        self.display()

    def setup(self):
        self.deck = []
        for card in DECK:
            self.deck.append(card)
        random.shuffle(self.deck)
        random.shuffle(self.deck)

        self.dealers_hand = []
        self.players_hand = []

    def get_hand_value(self, hand):
        res = 0
        hand = list(map(lambda card: card.split(" ")[1][:-1], hand))
        aces = 0

        for card in hand:
            if card == 'A':
                aces += 1
                res += 11
            elif card in FACES:
                res += 10
            else:
                res += int(card)
            
            if res > 21 and aces:
                aces -= 1
                res -= 10

        return res
    
    def offer_insurance(self, wager):
        clear_console()
        self.draw_current_hands()
        insurance_cost = wager // 2
        display_text("Would you like to buy insurance for $" + str(insurance_cost) + "? (y/n)", post_sleep_time=menu_post_sleep_time)
        choice = input("")

        if choice == 'n':
            return
        elif choice == 'y':
            self.player.subtract_balance(insurance_cost)
            self.pull_dealer_card()
            if self.get_hand_value(self.dealers_hand) == 21:
                result = insurance_cost * 2
                display_text("You won $" + str(result) + " from insurance", post_sleep_time=GAME_END_SLEEP_TIME)
                self.player.add_balance(result)
                self.player.stats.blackjack_history.add_match(insurance_cost, result, "Insurance", "".join(self.dealers_hand))
            else:
                result = wager * -1
                self.player.stats.blackjack_history.add_match(wager, result, "Insurance", "".join(self.dealers_hand))
        else:
            clear_console()
            display_text("You have two options. Pick one.")
            self.offer_insurance(wager)
    
    def pull_card(self, hand):
        pull = self.deck.pop()
        hand.append(pull)

        return pull

    def draw_current_hands(self):
        clear_console()
        print(JOKER, len(self.deck))
        print()
        print("Dealer's Hand: ", " ".join(self.dealers_hand))
        print()
        print("Your Hand: " + " ".join(self.players_hand))
        print()

    def play(self, wager):
        self.player.subtract_balance(wager)
        self.draw_current_hands()
        sleep(1)

        # dealer's draws first
        self.pull_dealer_card()

        # offer insurance for first pull ace
        if self.get_hand_value(self.dealers_hand) == 11 and self.player.get_balance() >= wager // 2:
            self.offer_insurance(wager)
            if self.get_hand_value(self.dealers_hand) == 21:
                self.display()
                return

        # player's turn
        for _ in range(2):
            clear_console()
            self.draw_current_hands()
            self.pull_player_card()

        # black jack!
        if self.get_hand_value(self.players_hand) == 21:
            result = wager * 3

            clear_console()
            self.draw_current_hands()
            self.player.add_balance(result)
            display_text("Black Jack! You won $" + str(result), post_sleep_time=GAME_END_SLEEP_TIME)
            self.player.stats.blackjack_history.add_match(wager, result, "".join(self.players_hand), "".join(self.dealers_hand))
            self.display()
            return

        choice = 'n'
        if self.player.get_balance() >= wager:
            display_text("Would you like to double down? (y/n)")
            choice = input("")

        if choice == 'y':
            self.player.subtract_balance(wager)
            wager = wager * 2
            self.draw_current_hands()
            self.pull_player_card()
            player_hand_value = self.get_hand_value(self.players_hand)
            if player_hand_value > 21:
                result = wager * -1
                self.draw_current_hands()
                display_text("You busted and lost $" + str(abs(result)), post_sleep_time=GAME_END_SLEEP_TIME)
                self.player.stats.blackjack_history.add_match(wager, result, "".join(self.players_hand), "".join(self.dealers_hand))
                self.display()
                return
            elif player_hand_value == 21:
                result = wager * 2

                clear_console()
                self.draw_current_hands()
                self.player.add_balance(result)
                display_text("21! You won $" + str(result), post_sleep_time=GAME_END_SLEEP_TIME)
                self.player.stats.blackjack_history.add_match(wager, result, "".join(self.players_hand), "".join(self.dealers_hand))
                self.display()
                return
        elif choice != 'n':
            clear_console()
            display_text("I too have big meaty claws, prohibiting me from accurately using my fingers.")
            self.display()
        elif choice == 'n':
            while self.get_hand_value(self.players_hand) < 21:
                clear_console()
                self.draw_current_hands()
                display_text("Would you like to hit? (y/n)", post_sleep_time=menu_post_sleep_time)
                choice = input("")

                if choice == 'n':
                    break
                elif choice == 'y':
                    clear_console()
                    self.draw_current_hands()
                    self.pull_player_card()
                else:
                    clear_console()
                    display_text("Can't gamble", newline=False)
                    display_text(", can't type", newline=False)
                    display_text(", what can you do?")
    
        player_hand_value = self.get_hand_value(self.players_hand)

        if player_hand_value > 21:
            clear_console()
            self.draw_current_hands()
            display_text("You busted and lost $" + str(wager))
            self.player.stats.blackjack_history.add_match(wager, wager * -1, "".join(self.players_hand), "".join(self.dealers_hand))
            self.display()
            return
        else:
            while self.get_hand_value(self.dealers_hand) < 17:
                clear_console()
                self.draw_current_hands()
                self.pull_dealer_card()
            
            dealer_hand_value = self.get_hand_value(self.dealers_hand)

            if dealer_hand_value > 21:
                result = wager * 2

                clear_console()
                self.draw_current_hands()
                display_text("Dealer busted! You won $" + str(result), post_sleep_time=GAME_END_SLEEP_TIME)
                self.player.add_balance(result)
                self.player.stats.blackjack_history.add_match(wager, result, "".join(self.players_hand), "".join(self.dealers_hand))
                self.display()
                return

            if player_hand_value == dealer_hand_value:
                result = wager

                clear_console()
                self.draw_current_hands()
                display_text("Push", post_sleep_time=GAME_END_SLEEP_TIME)
                self.player.add_balance(result)
                self.player.stats.blackjack_history.add_match(wager, result, "".join(self.players_hand), "".join(self.dealers_hand))
            elif player_hand_value > dealer_hand_value:
                result = wager * 2
                
                clear_console()
                self.draw_current_hands()
                self.player.add_balance(result)
                self.player.stats.blackjack_history.add_match(wager, result, "".join(self.players_hand), "".join(self.dealers_hand))
                display_text("You won $" + str(result) + "!", post_sleep_time=GAME_END_SLEEP_TIME)
            else:
                clear_console()
                self.draw_current_hands()
                self.player.stats.blackjack_history.add_match(wager, wager * -1, "".join(self.players_hand), "".join(self.dealers_hand))
                display_text("You lost $" + str(wager) + "!", post_sleep_time=GAME_END_SLEEP_TIME)

            self.display()
    

    def display(self):
        if self.player.get_balance() <= 0:
            self.casino.game_over()
            return
        if self.player.get_balance() >= 10000:
            self.casino.game_won()
            return

        self.setup()
        clear_console()
        display_text("Single Deck Black Jack", post_sleep_time=menu_post_sleep_time)
        display_text("Dealer stands on soft 17", post_sleep_time=menu_post_sleep_time)
        display_text("Black Jack pays 3x", post_sleep_time=menu_post_sleep_time)
        print()
        self.player.display_balance()
        display_text("Enter bet amount (whole numbers only) or type q to go back:", post_sleep_time=menu_post_sleep_time)
        choice = input("")

        if choice == 'q':
            self.casino.menu()
        elif choice.isdigit():
            if int(choice) > self.player.get_balance():
                clear_console()
                display_text("You're too broke for that")
                self.display()
            self.play(int(choice))
        else:
            clear_console()
            display_text("Get your eyes and fingers fixed")
            self.display()

    def pull_player_card(self):
        pull = self.pull_card(self.players_hand)
        display_text("You pulled " + pull)
        self.draw_current_hands()
    
    def pull_dealer_card(self):
        pull = self.pull_card(self.dealers_hand)
        display_text("Dealer pulls " + pull)
        self.draw_current_hands()
