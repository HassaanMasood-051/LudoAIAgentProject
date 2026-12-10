from environment.constants import YARD_POSITION, FINISHED_POSITION
def calculate_new_position(current_progress,dice_value):
    if type(dice_value) is not int or not 1 <= dice_value <= 6:
        raise ValueError("Dice value must be an integer between 1 and 6")
    if type(current_progress) is not int:
        raise ValueError("Token position must be an integer")
    if current_progress < YARD_POSITION or current_progress > FINISHED_POSITION:
        raise ValueError("Invalid token position")
    if current_progress == FINISHED_POSITION:
        return None
    if current_progress == YARD_POSITION:
        if dice_value == 6:
            return 0
        return None
    new_position = current_progress + dice_value
    if new_position > FINISHED_POSITION:
        return None

    return new_position
