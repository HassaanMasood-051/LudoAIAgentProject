from agents.random_agent import RandomAgent
from agents.greedy_agent import GreedyAgent
from agents.expectimax_agent import ExpectimaxAgent
from agents.human_agent import HumanAgent
from display import play_visual_game


def make_expectimax_2(color):
    return ExpectimaxAgent(color, 2)


AGENT_CHOICES = {
    "1": ("Human", HumanAgent),
    "2": ("Random", RandomAgent),
    "3": ("Greedy (GBFS)", GreedyAgent),
    "4": ("Expectimax (depth 2)", make_expectimax_2),
}


def ask_agent(player_name, allow_human):
    print()
    print("Choose agent for", player_name)
    for key in AGENT_CHOICES:
        name = AGENT_CHOICES[key][0]
        if name == "Human" and not allow_human:
            continue
        print(" ", key, "-", name)

    while True:
        choice = input("Your choice: ").strip()
        if choice in AGENT_CHOICES:
            if AGENT_CHOICES[choice][0] == "Human" and not allow_human:
                continue
            return AGENT_CHOICES[choice][1]
        print("Invalid choice.")


def main():
    print("=== LUDO AI (2 players) ===")
    print("1 - Watch AI vs AI (board window)")
    print("2 - Play against an AI (board window)")
    print("3 - Quit")
    mode = input("Select mode: ").strip()

    if mode == "1":
        red_class = ask_agent("RED", False)
        green_class = ask_agent("GREEN", False)
        play_visual_game(red_class("RED"), green_class("GREEN"))

    elif mode == "2":
        print("You are RED. The board opens in a window.")
        print("When it is your turn, type the piece number here in the terminal.")
        green_class = ask_agent("GREEN (computer)", False)
        play_visual_game(HumanAgent("RED"), green_class("GREEN"), 1.0)

    else:
        print("Bye!")


if __name__ == "__main__":
    main()
