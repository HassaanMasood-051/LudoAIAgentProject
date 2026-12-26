SAFE = {0, 8, 13, 21, 26, 34, 39, 47}
START = {"RED": 0, "GREEN": 26}
DANGER_WEIGHT = 8


def side_score(progress_list, color):
    """
    progress_list: 4 integers ki list, har goti ki progress
    color: "RED" ya "GREEN"
    Returns: int, us player ke total points
    """

    if color not in START:
        raise ValueError("Invalid color")

    if len(progress_list) != 4:
        raise ValueError("Progress list must contain 4 items")

    total = 0

    for progress in progress_list:

        if progress < -1 or progress > 58:
            raise ValueError("Invalid progress")

        if progress == -1:
            points = 0

        elif progress == 58:
            points = 108

        elif 52 <= progress <= 57:
            points = progress + 5

        else:
            actual_square = (START[color] + progress) % 52
            points = progress

            if actual_square in SAFE:
                points += 5

        total += points

    return total


def get_progress_list(player):
    progress_list = []
    for token in player.tokens:
        progress_list.append(token.progress)
    return progress_list


def get_other_color(color):
    if color == "RED":
        return "GREEN"
    return "RED"


def count_tokens_in_danger(game, color):
    # color ki wo gotiyan jo track pe hain, safe square pe nahi hain,
    # aur opponent ki koi goti unse 1 se 6 qadam peeche hai (dice se kat sakti hain)
    other_color = get_other_color(color)
    my_player = None
    other_player = None

    for player in game.state.players:
        if player.color == color:
            my_player = player
        else:
            other_player = player

    count = 0

    for token in my_player.tokens:
        my_square = game.board.get_absolute_position(color, token.progress)

        if my_square is None or my_square in SAFE:
            continue

        for other_token in other_player.tokens:
            other_square = game.board.get_absolute_position(other_color, other_token.progress)

            if other_square is None:
                continue

            gap = (my_square - other_square) % 52

            if 1 <= gap <= 6:
                count += 1
                break

    return count


def evaluate(game, color):
    # board ko ek number do: bada number = color ke liye acha board
    if game.state.winner == color:
        return 10000
    if game.state.winner is not None:
        return -10000

    other_color = get_other_color(color)
    my_score = 0
    other_score = 0

    for player in game.state.players:
        if player.color == color:
            my_score = side_score(get_progress_list(player), color)
        else:
            other_score = side_score(get_progress_list(player), other_color)

    my_danger = count_tokens_in_danger(game, color)
    other_danger = count_tokens_in_danger(game, other_color)

    return my_score - other_score - DANGER_WEIGHT * my_danger + DANGER_WEIGHT * other_danger
