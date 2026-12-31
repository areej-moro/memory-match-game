"""The three difficulty levels."""

from enum import Enum


class Difficulty(Enum):
    EASY = (3, 4)
    MEDIUM = (4, 4)
    HARD = (4, 6)

    @property
    def rows(self):
        return self.value[0]

    @property
    def columns(self):
        return self.value[1]

    @property
    def total_cards(self):
        return self.rows * self.columns

    @property
    def total_pairs(self):
        return self.total_cards // 2
