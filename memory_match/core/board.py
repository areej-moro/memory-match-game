"""Creates and holds the shuffled cards."""

import random

from memory_match.core.card import Card
from memory_match.core.difficulty import Difficulty


class Board:
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.cards = []

        self.create_cards()
        self.shuffle_cards()

    def create_cards(self):
        self.cards = []

        for value in range(self.difficulty.total_pairs):
            self.cards.append(Card(value))
            self.cards.append(Card(value))

    def shuffle_cards(self):
        random.shuffle(self.cards)

    def reset(self):
        self.create_cards()
        self.shuffle_cards()