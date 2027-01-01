"""Tests for fixes 1-4."""

import builtins
import json
import os
import tempfile
from pathlib import Path
from unittest.mock import patch

import main
from memory_match.persistence.results_manager import DEFAULT_FILE, ResultsManager


def record(name, score, elapsed_time, difficulty="EASY"):
    return {"player_name": name, "difficulty": difficulty, "attempts": 6,
            "elapsed_time": elapsed_time, "score": score}


# 1. Console: invalid second cards must not freeze the game
saved = []
inputs = iter([
    "Sara", "1",
    "0", "0", "abc", "99", "2",  # same card, text, out of range, then mismatch
    "",                          # Enter hides the cards
    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11",
])

with patch("random.shuffle", lambda cards: None), \
        patch.object(builtins, "input", lambda prompt="": next(inputs)), \
        patch.object(ResultsManager, "save_result",
                     lambda self, game: saved.append(game.attempts)):
    main.main()

assert saved == [7]

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "results.json")
    backup = path + ".bak"
    manager = ResultsManager(path)

    # 2 and 3. Bad files load as empty and are backed up
    for content in [b"not json", b'{"a": 1}', b"\xff\xfe\x00"]:
        Path(path).write_bytes(content)
        assert manager.load_results() == []
        assert Path(backup).read_bytes() == content

    # 3. Bad entries are skipped, good ones are kept
    good = record("Mona", 500, 40)
    wrong_type = {**good, "score": "high"}
    Path(path).write_text(json.dumps([1, "x", {}, wrong_type, good]))
    assert manager.load_results() == [good]

# 4. The default file is in the project folder, not the current folder
assert DEFAULT_FILE.parent == Path(main.__file__).resolve().parent

print("\nAll fix tests passed!")