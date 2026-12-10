from abc import ABC, abstractmethod

from environment.constants import PLAYER_COLORS


class BaseAgent(ABC):

    def __init__(self, color):

        if color not in PLAYER_COLORS:
            raise ValueError("Invalid player color")

        self.color = color

    @abstractmethod
    def choose_action(self, game):
        """
        Choose a legal move from the current game state.

        Returns:
            A legal move dictionary, or None if no moves are available.
        """
        pass
