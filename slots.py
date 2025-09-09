from game import Game
from util import *
import random

GRAPE = "\U0001f347"
CHERRY = "\U0001f352"
BELL = "\U0001F514"
SEVEN = "\U0001f911"
TILES = [SEVEN, GRAPE, CHERRY, BELL]
FRUITS = set([GRAPE, CHERRY])
GAME_END_SLEEP_TIME = 4

class Slots(Game):
    def __init__(self, casino, player):
        super().__init__(casino, player)
        self.left_position = random.randint(0, len(TILES) - 1)
        self.middle_position = random.randint(0, len(TILES) - 1)
        self.right_position = random.randint(0, len(TILES) - 1)
        self.previous_bet = 0
        self.display()

    def play(self, wager: int):
        self.player.subtract_balance(wager)
        clear_console()
        self.roll()

        result = wager * -1
        if TILES[self.left_position] in FRUITS and TILES[self.middle_position] in FRUITS and TILES[self.right_position] in FRUITS:
            result = wager * 5
        if TILES[self.left_position] == GRAPE and TILES[self.middle_position] == GRAPE and TILES[self.right_position] == GRAPE:
            result = wager * 10
        if TILES[self.left_position] == CHERRY and TILES[self.middle_position] == CHERRY and TILES[self.right_position] == CHERRY:
            result = wager * 10
        if TILES[self.left_position] == BELL and TILES[self.middle_position] == BELL and TILES[self.right_position] == BELL:
            result = wager * 25
        if TILES[self.left_position] == SEVEN and TILES[self.middle_position] == SEVEN and TILES[self.right_position] == SEVEN:
            result = wager * 50

        if result > 0:
            display_text("You won $" + str(result) + "!", post_sleep_time=GAME_END_SLEEP_TIME)
            self.player.add_balance(result)
        else:
            display_text("You lost $" + str(wager), post_sleep_time=GAME_END_SLEEP_TIME)
        
        roll_result = TILES[self.left_position] + TILES[self.middle_position] + TILES[self.right_position]
        self.player.stats.slots_history.add_match(wager, result, roll_result)

        self.display()


    def display(self):
        if self.player.get_balance() <= 0:
            self.casino.game_over()
            return
        if self.player.get_balance() >= 10000:
            self.casino.game_won()
            return

        clear_console()
        self.draw_current_roll(2)
        print()
        display_text("Any 3 fruit pays 5x", post_sleep_time=menu_post_sleep_time)
        display_text("3 " + GRAPE + " or 3 " + CHERRY + " pays 10x", post_sleep_time=menu_post_sleep_time)
        display_text("3 " + BELL + " pays 25x", post_sleep_time=menu_post_sleep_time)
        display_text("3 " + SEVEN + " pays 50x", post_sleep_time=menu_post_sleep_time)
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
            display_text("Did you get crumbs all over your keyboard? Try again.")
            self.display()

    def draw_current_roll(self, index: int):
        clear_console()
        top_row = "  " + TILES[self.left_position - 1] + TILES[self.middle_position - 1] + TILES[self.right_position - 1]
        middle_row = "- " + TILES[self.left_position] + TILES[self.middle_position] + TILES[self.right_position] + " -"
        bottom_row = ("  " + TILES[(self.left_position + 1) % len(TILES)]
                      + TILES[(self.middle_position + 1) % len(TILES)]
                      + TILES[(self.right_position + 1) % len(TILES)])
        
        print(top_row)
        print(middle_row)
        print(bottom_row)

    def roll(self):
        for i in range(3):
            tiles_to_pass = random.randint(50,100)

            while tiles_to_pass:
                if i == 0:
                    self.left_position = (self.left_position + 1) % len(TILES)
                if i == 1:
                    self.middle_position = (self.middle_position + 1) % len(TILES)
                if i == 2:
                    self.right_position = (self.right_position + 1) % len(TILES)
                
                clear_console()
                self.draw_current_roll(i)
                if tiles_to_pass > 30:
                    sleep(0.01)
                elif tiles_to_pass > 15:
                    sleep(0.05)
                elif tiles_to_pass > 10:
                    sleep(0.1)
                elif tiles_to_pass > 4:
                    sleep(0.2)
                elif tiles_to_pass > 3:
                    sleep(0.4)
                elif tiles_to_pass > 2:
                    sleep(0.8)
                tiles_to_pass -= 1