from util import *
from player import Player
from roulette import Roulette
from slots import Slots
from blackjack import Blackjack
import sys

class Casino:
    def __init__(self):
        self.game_ended = False
        self.player = None
        self.intro()

    def intro(self):
        clear_console()
        display_text("It's Gamba time!")
        display_text("You will start at $100 and in order to escape, you must make $10,000 before going broke.", post_sleep_time=default_sleep_time * 2)
        clear_console()
        display_text("Enter your name:")
        self.player = Player(self, input(""))
        sleep()
        clear_console()
        display_text("Welcome to the Gamba,", newline=False)
        display_text(' ' + self.player.name + ',', newline=False)
        display_text(" today we find out how much you hate yourself :)", post_sleep_time=default_sleep_time * 3)
        self.menu()

    def menu(self):
        clear_console()
        display_text("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-", post_sleep_time=menu_post_sleep_time)
        display_text("How would you like to degen?", post_sleep_time=menu_post_sleep_time)
        display_text("1: ALWAYS GREEN", post_sleep_time=menu_post_sleep_time)
        display_text("2: IM A SUCKA FOR THE SLOTS", post_sleep_time=menu_post_sleep_time)
        display_text("3: TIME TO GET BLACK ON THE JACK", post_sleep_time=menu_post_sleep_time)
        display_text("stats: how bad is it :(", post_sleep_time=menu_post_sleep_time)
        display_text("q: every gambler quits before they hit big", post_sleep_time=menu_post_sleep_time)
        display_text("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-", post_sleep_time=menu_post_sleep_time)

        choice = input("")
        clear_console()

        match choice:
            case '1':
                Roulette(self, self.player)
            case '2':
                Slots(self, self.player)
            case '3':
                Blackjack(self, self.player)
            case 'stats':
                self.player.stats.display()
            case 'q':
                self.quit_game()
            case _:
                display_text("Are you slow?")
                display_text("pick a valid option.")
                self.menu()

    def quit_game(self):
        clear_console()
        display_text("Your progress will not be saved.")
        display_text("goodbye :D")
        sys.exit("Game Ended")

    def game_over(self):
        clear_console()
        sleep(1)
        display_text("Game", newline=False, post_sleep_time=1.5, speed=0.2)
        display_text(" Over", speed=0.2)
        self.end_game()
    
    def game_won(self):
        clear_console()
        display_text("You beat the game with a final balance of $" + str(self.player.get_balance()) + "!")
        self.end_game()

    def end_game(self):
        self.game_ended = True
        print("")
        display_text("Would you like to see your final stats? (y/n)")
        choice = input("")

        if choice == "y":
            self.player.stats.display()
        else:
            self.quit_game()

Casino()