class Match:
    def __init__(self, wager: int | None = 0, result: int | None = 0):
        self.wager = wager
        self.result = result

class RouletteMatch(Match):
    def __init__(self, wager: int, result: int, choice: str, roll_result: str):
        super().__init__(wager, result)
        self.game = "Roulette"
        self.choice = choice
        self.roll_result = roll_result

class SlotsMatch(Match):
    def __init__(self, wager: int, result: int, slot_line: str):
        super().__init__(wager, result)
        self.game = "Slots"
        self.slot_line = slot_line

class BlackJackMatch(Match):
    def __init__(self, wager: int, result: int, player_hand: str, dealer_hand: str):
        super().__init__(wager, result)
        self.game = "Black Jack"
        self.player_hand = player_hand
        self.dealer_hand = dealer_hand