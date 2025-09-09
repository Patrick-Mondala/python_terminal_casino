from stats import Stats
from util import *

class Player:
    def __init__(self, casino, name):
        self.casino = casino
        self.name = name
        self.stats = Stats(casino)

    def display_balance(self):
        display_text("Your balance is: $" + str(self.stats.balance), post_sleep_time=menu_post_sleep_time)

    def get_balance(self):
        return self.stats.balance
    
    def add_balance(self, amount: int):
        self.stats.balance += amount

    def subtract_balance(self, amount: int):
        self.stats.balance -= amount