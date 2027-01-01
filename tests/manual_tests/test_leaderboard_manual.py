"""Tests for the leaderboard."""

import json
import os
import tempfile
from pathlib import Path

from memory_match.core.difficulty import Difficulty
from memory_match.persistence.results_manager import ResultsManager


def record(name, score, elapsed_time, difficulty="EASY"):
    return {"player_name": name, "difficulty": difficulty, "attempts": 6,
            "elapsed_time": elapsed_time, "score": score}


with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "results.json")
    manager = ResultsManager(path)

    # no file yet
    assert manager.get_top_results(Difficulty.EASY) == []

    data = [record("A", 400, 30), record("B", 500, 50),
            record("C", 500, 20), record("D", 900, 10, "HARD")]
    Path(path).write_text(json.dumps(data))

    # one difficulty, best score first, then fastest, up to the limit
    top = manager.get_top_results(Difficulty.EASY, limit=2)
    assert [r["player_name"] for r in top] == ["C", "B"]

    # a difficulty with no results
    assert manager.get_top_results(Difficulty.MEDIUM) == []

print("All leaderboard tests passed!")