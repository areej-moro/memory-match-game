"""The rules of one game, independent of any user interface."""


import time

from memory_match.core.board import Board
from memory_match.core.card import CardState
from memory_match.core.difficulty import Difficulty
from memory_match.core.player import Player
from memory_match.core.scoring import Scoring


class Game:
    def __init__(self, player: Player, difficulty: Difficulty):
        self._player = player
        self._difficulty = difficulty
        self._board = Board(difficulty)

        self._attempts = 0
        self._matched_pairs = 0
        self._selected_cards = []

        self._start_time = None
        self._end_time = None

        self._is_waiting = False
        self._is_completed = False

    # ---------- Properties ----------

    @property
    def player(self):
        return self._player

    @property
    def difficulty(self):
        return self._difficulty

    @property
    def board(self):
        return self._board

    @property
    def attempts(self):
        return self._attempts

    @property
    def matched_pairs(self):
        return self._matched_pairs

    @property
    def remaining_pairs(self):
        return self._difficulty.total_pairs - self._matched_pairs

    @property
    def is_waiting(self):
        return self._is_waiting

    @property
    def is_completed(self):
        return self._is_completed

    # ---------- Timer ----------

    def _start_timer(self):
        if self._start_time is None:
            self._start_time = time.monotonic()

    def get_elapsed_time(self):
        if self._start_time is None:
            return 0

        if self._end_time is not None:
            return int(self._end_time - self._start_time)

        return int(time.monotonic() - self._start_time)

    # ---------- Scoring ----------

    def calculate_score(self):
        return Scoring.calculate_score(
            self._matched_pairs,
            self._attempts,
            self.get_elapsed_time()
        )

    # ---------- Card Selection ----------

    def select_card(self, index: int):
        if self._is_completed or self._is_waiting:
            return "ignored"

        if not 0 <= index < len(self._board.cards):
            raise IndexError("Invalid card position.")

        card = self._board.cards[index]

        if card.state != CardState.HIDDEN:
            return "ignored"

        self._start_timer()

        card.reveal()
        self._selected_cards.append(index)

        if len(self._selected_cards) == 1:
            return "first"

        self._attempts += 1

        first_index, second_index = self._selected_cards

        first_card = self._board.cards[first_index]
        second_card = self._board.cards[second_index]

        if first_card.value == second_card.value:
            first_card.match()
            second_card.match()

            self._matched_pairs += 1
            self._selected_cards.clear()

            if self._matched_pairs == self._difficulty.total_pairs:
                self._is_completed = True
                self._end_time = time.monotonic()
                return "completed"

            return "match"

        self._is_waiting = True
        return "mismatch"

    # ---------- Hide Mismatched Cards ----------

    def hide_mismatched_cards(self):
        if not self._is_waiting:
            return False

        for index in self._selected_cards:
            self._board.cards[index].hide()

        self._selected_cards.clear()
        self._is_waiting = False

        return True

    # ---------- Restart ----------

    def restart(self):
        self._board.reset()

        self._attempts = 0
        self._matched_pairs = 0
        self._selected_cards.clear()

        self._start_time = None
        self._end_time = None

        self._is_waiting = False
        self._is_completed = False
