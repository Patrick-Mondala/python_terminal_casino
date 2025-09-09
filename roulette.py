from game import Game
import random
from util import *

GAME_END_SLEEP_TIME = 4
RED = "\U0001F7E5"
BLACK = "\U00002B1B"
GREEN = "\U0001F7E9"
TILES = [GREEN]

for i in range(36):
    if i % 2 == 0:
        TILES.append(BLACK)
    else:
        TILES.append(RED)

class Roulette(Game):
    def __init__(self, casino, player):
        super().__init__(casino, player)
        self.history = []
                
        self.position = random.randint(0, len(TILES) - 1)
        self.display()

    def play(self, wager: int):
        self.player.subtract_balance(wager)
        clear_console()
        self.draw_current_roll()
        print()
        display_text("Enter a number (1-36) or a color (red/black/green):", post_sleep_time=menu_post_sleep_time)
        choice = input("")
        
        if choice.isdigit() or choice == 'red' or choice == 'black' or choice == 'green':
            self.roll()
        else:
            clear_console()
            display_text("Consider learning how to type!")
            self.play(wager)

        result = wager * -1
        if choice.isdigit():
            if int(choice) == self.position:
                result = wager * 35
        elif choice == 'green' and TILES[self.position] == GREEN:
            result = wager * 35
        elif choice == 'red' and TILES[self.position] == RED:
            result = wager * 2
        elif choice == 'black' and TILES[self.position] == BLACK:
            result = wager * 2

        if result > 0:
            display_text("You won $" + str(result) + "!", post_sleep_time=GAME_END_SLEEP_TIME)
            self.player.add_balance(result)
        else:
            display_text("You lost $" + str(wager), post_sleep_time=GAME_END_SLEEP_TIME)
        
        roll_result = TILES[self.position] + " " + str(self.position)
        self.player.stats.roulette_history.add_match(wager, result, choice, roll_result)

        self.display()


    def display(self):
        if self.player.get_balance() <= 0:
            self.casino.game_over()
            return
        if self.player.get_balance() >= 10000:
            self.casino.game_won()
            return

        clear_console()
        self.draw_current_roll()
        print()
        display_text(RED + " or " + BLACK + " pays 2x", post_sleep_time=menu_post_sleep_time)
        display_text(GREEN + " or number pays 35x", post_sleep_time=menu_post_sleep_time)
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
            display_text("The keyboard was new to me once. What's your excuse?")
            self.display()

    def display_roll_history(self):
        print("Last 10 rolls: " + ", ".join(list(reversed(self.history[-10:]))))

    def draw_current_roll(self):
        self.display_roll_history()
        index = self.position
        print("                 |")
        if index < 8:
            current_roll = "".join(TILES[len(TILES) - 8 + index:]) # grab tiles from back of array
            current_roll += "".join(TILES[:index + 8]) # grab tiles from front of the array up to index + 8
            print(current_roll)
        elif index + 8 > len(TILES) - 1:
            current_roll = "".join(TILES[index - 8:])
            current_roll += "".join(TILES[:8 - (len(TILES) - 1 - index)])
            print(current_roll)
        else:
            print("".join(TILES[index - 8:index + 8]))
        print("                 |")

    def roll(self):
        tiles_to_pass = random.randint(200,350)

        while tiles_to_pass:
            self.position += 1
            if self.position >= len(TILES):
                self.position = 0
            
            clear_console()
            self.draw_current_roll()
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

        result = TILES[self.position] + " " + str(self.position)
        self.history.append(result)
        display_text(result)