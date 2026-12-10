import csv
import os
import sys
import time

from environment.game import Game
from agents.random_agent import RandomAgent
from agents.greedy_agent import GreedyAgent
from agents.expectimax_agent import ExpectimaxAgent


def make_expectimax_2(color):
    return ExpectimaxAgent(color, 2)


def play_one_game(red_agent, green_agent, max_steps=20000):
    # ek poora game khelta hai, jeetne wale ka color aur steps wapas karta hai
    game = Game()
    agents = {"RED": red_agent, "GREEN": green_agent}
    steps = 0

    while not game.is_game_over() and steps < max_steps:
        game.roll_dice()
        steps += 1

        if game.state.dice_value is None:
            continue

        current_color = game.get_current_player().color
        move = agents[current_color].choose_action(game)

        if move is None:
            game.skip_turn()
        else:
            game.apply_move(move["token_id"])

    return game.state.winner, steps


def run_match(make_agent_a, make_agent_b, num_games):
    # a aur b ke beech num_games khelta hai, har dusre game mein rang badalta hai
    wins_a = 0
    wins_b = 0
    draws = 0
    total_steps = 0
    nodes = 0
    start_time = time.perf_counter()

    for game_number in range(num_games):
        a_is_red = (game_number % 2 == 0)

        if a_is_red:
            agent_a = make_agent_a("RED")
            agent_b = make_agent_b("GREEN")
            winner, steps = play_one_game(agent_a, agent_b)
            a_color = "RED"
        else:
            agent_b = make_agent_b("RED")
            agent_a = make_agent_a("GREEN")
            winner, steps = play_one_game(agent_b, agent_a)
            a_color = "GREEN"

        total_steps += steps
        nodes += getattr(agent_a, "nodes_expanded", 0)
        nodes += getattr(agent_b, "nodes_expanded", 0)

        if winner is None:
            draws += 1
        elif winner == a_color:
            wins_a += 1
        else:
            wins_b += 1

    seconds = time.perf_counter() - start_time

    return {
        "games": num_games,
        "a_win_percent": round(100 * wins_a / num_games, 1),
        "b_win_percent": round(100 * wins_b / num_games, 1),
        "draws": draws,
        "average_steps": round(total_steps / num_games, 1),
        "seconds": round(seconds, 1),
        "nodes_expanded": nodes,
    }


def save_rows(rows, columns, path):
    os.makedirs("results", exist_ok=True)

    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def main():
    num_games = 200
    if len(sys.argv) > 1:
        num_games = int(sys.argv[1])

    matches = [
        ("Greedy", GreedyAgent, "Random", RandomAgent),
        ("Expectimax(d2)", make_expectimax_2, "Random", RandomAgent),
        ("Expectimax(d2)", make_expectimax_2, "Greedy", GreedyAgent),
    ]

    rows = []

    for name_a, make_a, name_b, make_b in matches:
        print("running:", name_a, "vs", name_b, "(", num_games, "games )")
        result = run_match(make_a, make_b, num_games)
        result["agent_a"] = name_a
        result["agent_b"] = name_b
        rows.append(result)
        print(result)

    columns = ["agent_a", "agent_b", "games", "a_win_percent", "b_win_percent",
               "draws", "average_steps", "seconds", "nodes_expanded"]
    save_rows(rows, columns, "results/results.csv")
    print("saved results/results.csv")


if __name__ == "__main__":
    main()
