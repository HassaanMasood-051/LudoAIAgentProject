from environment.constants import (TRACK_LENGTH,START_OFFSETS,YARD_POSITION,FINISHED_POSITION)
class Board:
    def get_absolute_position(self,player_color,progress):
        if player_color not in START_OFFSETS:
            raise ValueError("Invalid player color")
        if type(progress) is not int:
            raise ValueError("Progress must be an integer")
        if progress < YARD_POSITION or progress > FINISHED_POSITION:
            raise ValueError("Invalid token progress")
        if progress == YARD_POSITION or progress == FINISHED_POSITION:
            return None
        if progress >= TRACK_LENGTH:
            return None
        start_offset = START_OFFSETS[player_color]
        return (start_offset + progress) % TRACK_LENGTH

    def are_on_same_square(self,color1,progress1,color2,progress2):
        position1 = self.get_absolute_position(color1, progress1)
        position2 = self.get_absolute_position(color2, progress2)
        if position1 is None or position2 is None:
            return False
        return position1 == position2
