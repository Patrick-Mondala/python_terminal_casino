from util import *
from match import *

class History:
    def __init__(self, stats):
        self.stats = stats
        self.matches = []
    
    def generic_stat_display(self):
        largest_win = self.get_largest_win()
        largest_loss = self.get_largest_loss()

        display_text("Total Amount Wagered: $" + str(self.get_wagered_amount()), post_sleep_time=menu_post_sleep_time)
        if hasattr(largest_win, 'game'):
            display_text("Largest Win: $" + str(largest_win.result) + " playing " + largest_win.game, post_sleep_time=menu_post_sleep_time)
        if hasattr(largest_loss, 'game'):
            display_text("Largest Loss: $" + str(largest_loss.result) + " playing " + largest_loss.game, post_sleep_time=menu_post_sleep_time)
        print()

    def generic_menu_display(self):
        print()
        display_text("q: return to stats", post_sleep_time=menu_post_sleep_time)

        choice = input("")
        match choice:
            case 'q':
                self.stats.display()
            case _:
                clear_console()
                display_text("be so fr bro, you are not illiterate")
                self.display()

    def get_wagered_amount(self):
        wagered = 0

        for match in self.matches:
            wagered += match.wager

        return wagered

    def get_largest_win(self):
        largest_win = Match()

        for match in self.matches:
            largest_win = max(largest_win, match, key=lambda detail: detail.result)

        return largest_win

    def get_largest_loss(self):
        largest_loss = Match()

        for match in self.matches:
            largest_loss = min(largest_loss, match, key=lambda detail: detail.result)

        return largest_loss

'''
[TODO] ADD PAGINATION TO DISPLAY RESULTS
'''
class RouletteHistory(History):
    pass

    def add_match(self, wager: int, result: int, choice: str, roll_result: str):
        roulette_match = RouletteMatch(wager, result, choice, roll_result)
        self.matches.append(roulette_match)

    def display(self):
        clear_console()
        display_text("Roulette Stats", post_sleep_time=menu_post_sleep_time)
        self.generic_stat_display()

        display_text("Wager | Result | Choice | Roll", post_sleep_time=menu_post_sleep_time)
        display_text("===============================", post_sleep_time=menu_post_sleep_time)
        if not self.matches:
            display_text("You have not played Roulette yet.", post_sleep_time=menu_post_sleep_time)

        for detail in self.matches:
            display_text("$" + str(detail.wager) + " | $"
                         + str(detail.result) + " | "
                         + detail.choice + " | "
                         + detail.roll_result, post_sleep_time=menu_post_sleep_time)
        
        display_text("===============================", post_sleep_time=menu_post_sleep_time)

        self.generic_menu_display()

class SlotsHistory(History):
    pass

    def add_match(self, wager: int, result: int, slot_line: str):
        slots_match = SlotsMatch(wager, result, slot_line)
        self.matches.append(slots_match)

    def display(self):
        clear_console()
        display_text("Slots Stats", post_sleep_time=menu_post_sleep_time)
        self.generic_stat_display()

        display_text("Wager | Result | Line", post_sleep_time=menu_post_sleep_time)
        display_text("========================", post_sleep_time=menu_post_sleep_time)
        if not self.matches:
            display_text("You have not played Slots yet.", post_sleep_time=menu_post_sleep_time)

        for detail in self.matches:
            display_text("$" + str(detail.wager) + " | $"
                         + str(detail.result) + " | "
                         + detail.slot_line, post_sleep_time=menu_post_sleep_time)
        display_text("========================", post_sleep_time=menu_post_sleep_time)

        self.generic_menu_display()

class BlackJackHistory(History):
    pass

    def add_match(self, wager: int, result: int, player_hand: str, dealer_hand: str):
        blackjack_match = BlackJackMatch(wager, result, player_hand, dealer_hand)
        self.matches.append(blackjack_match)

    def display(self):
        clear_console()
        display_text("Black Jack Stats", post_sleep_time=menu_post_sleep_time)
        self.generic_stat_display()

        display_text("Wager | Result | Your Hand - Dealer's Hand", post_sleep_time=menu_post_sleep_time)
        display_text("===================================================", post_sleep_time=menu_post_sleep_time)
        if not self.matches:
            display_text("You have not played Black Jack yet.", post_sleep_time=menu_post_sleep_time)

        for detail in self.matches:
            display_text("$" + str(detail.wager) + " | $"
                         + str(detail.result) + " | "
                         + detail.player_hand + " - "
                         + detail.dealer_hand, post_sleep_time=menu_post_sleep_time)
        display_text("===================================================", post_sleep_time=menu_post_sleep_time)

        self.generic_menu_display()
