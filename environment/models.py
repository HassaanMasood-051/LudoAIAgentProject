from environment.constants import YARD_POSITION, FINISHED_POSITION

class Token:
    def __init__(self,token_id,progress=YARD_POSITION):
        self.token_id=token_id
        self.progress=progress
        
    @property
    def is_in_yard(self):
        return self.progress == YARD_POSITION

    @property
    def is_finished(self):
        return self.progress == FINISHED_POSITION


class Player:
    def __init__(self, color,tokens=None,consecutive_sixes=0):
        self.color = color
        if tokens is None:
            self.tokens = []
        else:
            self.tokens = tokens

        self.consecutive_sixes = consecutive_sixes

class GameState:
    def __init__(
        self,
        players=None,
        current_player_index=0,
        dice_value=None,
        winner=None,
        turn_number=1
    ):
        if players is None:
            self.players = []
        else:
            self.players = players

        self.current_player_index = current_player_index
        self.dice_value = dice_value
        self.winner = winner
        self.turn_number = turn_number
