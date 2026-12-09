import random
from environment.constants import DICE_MIN, DICE_MAX
class Dice:
    def __init__(self):
        self.fixed_value = None
    def roll(self):
        if self.fixed_value is not None:
            return self.fixed_value
        return random.randint(DICE_MIN, DICE_MAX)

    def set_fixed_roll(self,value):
        if type(value) is not int or not DICE_MIN <= value <= DICE_MAX:
            raise ValueError("Dice value must be an integer between 1 and 6")
        self.fixed_value = value

    def clear_fixed_roll(self):
        self.fixed_value = None
