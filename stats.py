from util import *
from history import *

class Stats:
    def __init__(self, casino):
        self.casino = casino
        self.balance = 100
        self.roulette_history = RouletteHistory(self)
        self.slots_history = SlotsHistory(self)
        self.blackjack_history = BlackJackHistory(self)
        self.total_histories = [self.roulette_history, self.slots_history, self.blackjack_history]

    def display(self):
        clear_console()
        largest_win = self.get_largest_win()
        largest_loss = self.get_largest_loss()

        display_text(self.casino.player.name + "'s stats")
        display_text("Balance: $" + str(self.balance), post_sleep_time=menu_post_sleep_time)
        display_text("Total Amount Wagered: $" + str(self.get_total_wagered_amount()), post_sleep_time=menu_post_sleep_time)
        if hasattr(largest_win, 'game'):
            display_text("Largest Win: $" + str(largest_win.result) + " playing " + largest_win.game, post_sleep_time=menu_post_sleep_time)
        if hasattr(largest_loss, 'game'):
            display_text("Largest Loss: $" + str(largest_loss.result) + " playing " + largest_loss.game, post_sleep_time=menu_post_sleep_time)
        print()
        display_text("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-", post_sleep_time=menu_post_sleep_time)
        display_text("1: show Roulette stats", post_sleep_time=menu_post_sleep_time)
        display_text("2: show Slots stats", post_sleep_time=menu_post_sleep_time)
        display_text("3: show Black Jack stats", post_sleep_time=menu_post_sleep_time)
        if self.casino.game_ended:
            display_text("q: quit the game", post_sleep_time=menu_post_sleep_time)
        else:
            display_text("q: return to main menu", post_sleep_time=menu_post_sleep_time)
        display_text("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-", post_sleep_time=menu_post_sleep_time)

        choice = input("")

        match choice:
            case '1':
                self.roulette_history.display()
            case '2':
                self.slots_history.display()
            case '3':
                self.blackjack_history.display()
            case "q":
                if self.casino.game_ended:
                    self.casino.quit_game()
                else:
                    self.casino.menu()
            case _:
                clear_console()
                display_text("please learn how to read.")
                self.display()
    
    def get_total_wagered_amount(self):
        total_wagered = 0
        
        for game in self.total_histories:
            total_wagered += game.get_wagered_amount()

        return total_wagered

    def get_largest_win(self):
        largest_win = Match()

        for game_history in self.total_histories:
            largest_win = max(largest_win, game_history.get_largest_win(), key=lambda detail: detail.result)

        return largest_win

    def get_largest_loss(self):
        largest_loss = Match()

        for game_history in self.total_histories:
            largest_loss = min(largest_loss, game_history.get_largest_loss(), key=lambda detail: detail.result)

        return largest_loss