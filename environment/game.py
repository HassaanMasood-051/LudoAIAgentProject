from copy import deepcopy
from environment.rules import calculate_new_position
from environment.constants import PLAYER_COLORS,TOKENS_PER_PLAYER,SAFE_TRACK_POSITIONS,YARD_POSITION,MAX_CONSECUTIVE_SIXES
from environment.models import Token, Player, GameState
from environment.board import Board
from environment.dice import Dice


class Game:
    def __init__(self):
        self.board = Board()
        self.dice = Dice()
        players = []
        for color in PLAYER_COLORS:
            tokens = []
            for i in range(TOKENS_PER_PLAYER):
                tokens.append(Token(i))
            players.append(Player(color,tokens))
        self.state = GameState(players)

    def get_current_player(self):
        return self.state.players[self.state.current_player_index]

    def get_legal_moves(self):
        if self.is_game_over() or self.state.dice_value is None:
            return []
        player = self.get_current_player()
        legal_moves = []
        for token in player.tokens:
            new_position = calculate_new_position(token.progress,self.state.dice_value)
            if new_position is not None:
                legal_moves.append({
                    "token_id": token.token_id,
                    "current_position": token.progress,
                    "new_position": new_position
                })
        return legal_moves

    def apply_move(self,token_id):
        if self.is_game_over():
            return False
        legal_moves = self.get_legal_moves()
        for move in legal_moves:
            if move["token_id"] == token_id:
                player = self.get_current_player()
                for token in player.tokens:
                    if token.token_id == token_id:
                        token.progress = move["new_position"]
                        self.handle_capture(token)
                        self.check_winner()
                        dice_value = self.state.dice_value
                        self.state.dice_value = None
                        if self.is_game_over():
                            return True
                        if dice_value != 6:
                            self.switch_player()
                        return True
        return False

    def switch_player(self):
        self.state.current_player_index = (self.state.current_player_index + 1) % len(self.state.players)
        self.state.turn_number += 1

    def skip_turn(self):
        if self.is_game_over() or self.state.dice_value is None:
            return False
        if self.get_legal_moves():
            return False
        dice_value = self.state.dice_value
        self.state.dice_value = None
        if dice_value != 6:
            self.switch_player()
        return True

    def handle_capture(self, moving_token):
        current_player = self.get_current_player()
        for opponent in self.state.players:
            if opponent.color == current_player.color:
                continue
            for opponent_token in opponent.tokens:
                if not self.board.are_on_same_square(current_player.color,moving_token.progress,opponent.color,opponent_token.progress):
                    continue
                position = self.board.get_absolute_position(current_player.color,moving_token.progress)
                if position not in SAFE_TRACK_POSITIONS:
                    opponent_token.progress = YARD_POSITION

    def roll_dice(self):
        if self.is_game_over() or self.state.dice_value is not None:
            return None
        player = self.get_current_player()
        value = self.dice.roll()
        if value == 6:
            player.consecutive_sixes += 1
        else:
            player.consecutive_sixes = 0

        if player.consecutive_sixes == MAX_CONSECUTIVE_SIXES:
            player.consecutive_sixes = 0
            self.switch_player()
            return value
        self.state.dice_value = value
        return value

    def check_winner(self):
        for player in self.state.players:
            if all(token.is_finished for token in player.tokens):
                self.state.winner = player.color
                return player.color
        return None

    def clone(self):
        return deepcopy(self)

    def simulate_move(self, token_id):
        simulated_game = self.clone()
        if not simulated_game.apply_move(token_id):
            return None
        return simulated_game

    def get_successor_states(self):
        successors = []
        for move in self.get_legal_moves():
            simulated_game = self.simulate_move(move["token_id"])
            if simulated_game is not None:
                successors.append({
                    "move": move,
                    "game": simulated_game
                })
        return successors

    def simulate_roll(self, value):
        if self.is_game_over() or self.state.dice_value is not None:
            return None
        if type(value) is not int or not 1 <= value <= 6:
            return None
        simulated_game = self.clone()
        player = simulated_game.get_current_player()
        if value == 6:
            player.consecutive_sixes += 1
        else:
            player.consecutive_sixes = 0
        if player.consecutive_sixes == MAX_CONSECUTIVE_SIXES:
            player.consecutive_sixes = 0
            simulated_game.switch_player()
            return simulated_game
        simulated_game.state.dice_value = value
        return simulated_game

    def get_dice_outcomes(self):
        outcomes = []
        for value in range(1, 7):
            outcomes.append({
                "value": value,
                "probability": 1 / 6
            })
        return outcomes

    def get_chance_successors(self):
        if self.is_game_over() or self.state.dice_value is not None:
            return []
        successors = []
        for outcome in self.get_dice_outcomes():
            simulated_game = self.simulate_roll(outcome["value"])
            if simulated_game is None:
                continue
            if not simulated_game.has_legal_moves():
                if simulated_game.state.dice_value is not None:
                    simulated_game.skip_turn()
            successors.append({
                "dice_value": outcome["value"],
                "probability": outcome["probability"],
                "game": simulated_game
            })
        return successors

    def has_legal_moves(self):
        return len(self.get_legal_moves()) > 0

    def is_game_over(self):
        return self.state.winner is not None
