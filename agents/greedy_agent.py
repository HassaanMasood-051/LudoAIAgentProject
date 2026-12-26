from agents.base_agent import BaseAgent
from agents.heuristic import evaluate


def choose_best_move(game, my_color):
    # har legal move ke baad ka nakli game milta hai
    successors = game.get_successor_states()

    # agar koi move nahi chal sakta
    if len(successors) == 0:
        return None

    best_move = None
    best_score = -1000000

    for item in successors:
        new_game = item["game"]
        move = item["move"]

        score = evaluate(new_game, my_color)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


class GreedyAgent(BaseAgent):

    def choose_action(self, game):
        return choose_best_move(game, self.color)
