"""Saving and loading results (Phase 2)."""

import json
import os
import shutil
from pathlib import Path

# results.json in the project folder, wherever the game is started from
DEFAULT_FILE = Path(__file__).resolve().parents[2] / "results.json"

# every saved result must have these fields and types
FIELDS = {
    "player_name": str,
    "difficulty": str,
    "attempts": int,
    "elapsed_time": int,
    "score": int,
}


class ResultsManager:
    def __init__(self, file_path=DEFAULT_FILE):
        self.file_path = file_path

    def save_result(self, game):
        if not game.is_completed:
            raise ValueError("Cannot save an incomplete game.")

        result = {
            "player_name": game.player.name,
            "difficulty": game.difficulty.name,
            "attempts": game.attempts,
            "elapsed_time": game.get_elapsed_time(),
            "score": game.calculate_score()
        }

        results = self.load_results()
        results.append(result)

        # write a temporary file first, then swap it in, so a crash
        # in the middle of writing cannot damage the old file
        temp_path = f"{self.file_path}.tmp"

        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(results, file, indent=4)

        os.replace(temp_path, self.file_path)

    def load_results(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return []
        except ValueError:  # broken JSON or invalid UTF-8
            self._backup()
            return []

        if not isinstance(data, list):
            self._backup()
            return []

        results = [item for item in data if self._is_valid(item)]

        if len(results) != len(data):
            self._backup()

        return results

    def get_top_results(self, difficulty, limit=5):
        """Best scores for one difficulty; faster time wins a tie."""
        results = [
            result for result in self.load_results()
            if result["difficulty"] == difficulty.name
        ]
        results.sort(key=lambda r: (-r["score"], r["elapsed_time"]))
        return results[:limit]

    def _backup(self):
        """Keep a copy of a bad file before a save replaces it."""
        shutil.copyfile(self.file_path, f"{self.file_path}.bak")

    @staticmethod
    def _is_valid(item):
        return isinstance(item, dict) and all(
            isinstance(item.get(key), kind) for key, kind in FIELDS.items()
        )