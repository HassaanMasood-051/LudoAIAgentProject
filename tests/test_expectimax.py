import random

from environment.game import Game
from agents.greedy_agent import GreedyAgent
from agents.expectimax_agent import ExpectimaxAgent

def make_game_with_dice(dice_value):
    game = Game()
    game.dice.set_fixed_roll(dice_value)
    game.roll_dice()
    return game

def random_positions(seed, steps):
    random.seed(seed)
    game = Game()
    for _ in range(steps):
        if game.is_game_over():
            break
        game.dice.clear_fixed_roll()
        game.roll_dice()
        if game.state.dice_value is None:
            continue
        moves = game.get_legal_moves()
        if len(moves) == 0:
            game.skip_turn()
        else:
            game.apply_move(random.choice(moves)["token_id"])
    game.dice.clear_fixed_roll()
    game.roll_dice()
    return game

def make_capture_game():
    game = Game()
    game.state.players[0].tokens[0].progress = 5
    game.state.players[0].tokens[1].progress = 20
    game.state.players[1].tokens[0].progress = 36
    game.dice.set_fixed_roll(5)
    game.roll_dice()
    return game

def test_expectimax_returns_legal_move_and_counts_nodes():
    game = make_capture_game()
    agent = ExpectimaxAgent("RED", 2)
    move = agent.choose_action(game)
    assert move in game.get_legal_moves()
    assert agent.nodes_expanded > 0

def test_expectimax_none_when_no_move():
    game = make_game_with_dice(3)
    assert ExpectimaxAgent("RED", 2).choose_action(game) is None

def test_expectimax_depth_1_matches_greedy():
    checked = 0
    for seed in range(40):
        game = random_positions(seed, 80)
        if game.is_game_over() or game.state.dice_value is None:
            continue
        color = game.get_current_player().color
        greedy_move = GreedyAgent(color).choose_action(game)
        expectimax_move = ExpectimaxAgent(color, 1).choose_action(game)
        assert greedy_move == expectimax_move
        checked += 1
    assert checked > 10
