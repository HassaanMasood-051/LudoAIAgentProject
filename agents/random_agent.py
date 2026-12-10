import random

from agents.base_agent import BaseAgent


def choose_random_move(moves):
    # moves khaali ho to None, warna koi bhi ek move
    if len(moves) == 0:
        return None

    size = len(moves)
    pick = random.randint(0, size - 1)
    return moves[pick]


class RandomAgent(BaseAgent):

    def choose_action(self, game):
        return choose_random_move(game.get_legal_moves())
