"""A single card and its allowed state changes."""

# define and maintain valid values
from enum import Enum

class CardState(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    MATCHED = "matched"


class Card:
    """A card with a fixed value and a protected state."""
    def __init__(self, value):
        self._value = value
        self._state = CardState.HIDDEN

    @property
    def value(self):
        return self._value

    @property
    def state(self):
        return self._state

    def reveal(self):
        if self._state != CardState.HIDDEN:
            raise ValueError("Only hidden cards can be revealed.")

        self._state = CardState.REVEALED

    def hide(self):
        if self._state != CardState.REVEALED:
            raise ValueError("Only revealed cards can be hidden.")

        self._state = CardState.HIDDEN

    def match(self):
        if self._state != CardState.REVEALED:
            raise ValueError("Only revealed cards can be matched.")

        self._state = CardState.MATCHED

