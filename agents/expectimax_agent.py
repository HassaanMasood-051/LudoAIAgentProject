from agents.base_agent import BaseAgent
from agents.heuristic import evaluate

class ExpectimaxAgent(BaseAgent):
    def __init__(self, color, depth=2):
        super().__init__(color)
        self.depth = depth
        self.nodes_expanded = 0

    def choose_action(self, game):
        successors = game.get_successor_states()

        if len(successors) == 0:
            return None

        best_move = None
        best_value = -1000000000

        for item in successors:
            value = self.get_value(item["game"], self.depth)
            if value > best_value:
                best_value = value
                best_move = item["move"]

        return best_move

    def get_value(self, game, depth):
        self.nodes_expanded += 1

        if depth == 0 or game.is_game_over():
            return evaluate(game, self.color)

        if game.state.dice_value is None:
            return self.get_chance_value(game, depth)

        return self.get_decision_value(game, depth)

    def get_chance_value(self, game, depth):
        total = 0

        for item in game.get_chance_successors():
            value = self.get_value(item["game"], depth - 1)
            total += item["probability"] * value

        return total

    def get_decision_value(self, game, depth):
        successors = game.get_successor_states()

        if len(successors) == 0:
            return evaluate(game, self.color)

        values = []
        for item in successors:
            values.append(self.get_value(item["game"], depth - 1))

        if game.get_current_player().color == self.color:
            return max(values)

        return min(values)
