from agents.base_agent import BaseAgent
from display import describe_move


class HumanAgent(BaseAgent):
    # display.py is flag se jaanta hai ke is baari par board dikhana hai
    is_human = True

    def choose_action(self, game):
        moves = game.get_legal_moves()

        if len(moves) == 0:
            return None

        print("Your options:")
        for move in moves:
            print("  " + describe_move(move))

        valid_ids = []
        for move in moves:
            valid_ids.append(move["token_id"])

        while True:
            text = input("Choose a piece number: ")

            if text.isdigit() and int(text) in valid_ids:
                chosen_id = int(text)
                break

            print("Invalid choice, try again.")

        for move in moves:
            if move["token_id"] == chosen_id:
                return move
