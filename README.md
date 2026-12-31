# Memory Match Game

A Memory Match game developed as the Python final project for the ITI AI & Machine Learning track.

## Project Status

- [x] Core game logic
- [x] Player and difficulty management
- [x] Scoring system
- [x] JSON persistence
- [x] Manual component tests
- [x] Integration test
- [x] Console-based game flow
- [ ] Tkinter GUI
- [ ] Leaderboard

## Features Implemented

- Three difficulty levels:
  - Easy: 3×4 board (6 pairs)
  - Medium: 4×4 board (8 pairs)
  - Hard: 4×6 board (12 pairs)
- Random card generation and shuffling.
- Card states: hidden, revealed, and matched.
- Match and mismatch handling.
- Game completion detection.
- Player name validation.
- Timer starting with the first card selection.
- Attempts and matched-pair tracking.
- Score calculation based on matches, mistakes, and elapsed time.
- Saving and loading completed game results using JSON.
- Restarting the game.

## Requirements

- Python 3.8+
- No third-party packages required.

## How to Run

From the project root directory, run:

```bash
python main.py
```

## Testing

Run the manual tests from the project root using:

```bash
python -m tests.manual_tests.test_card_manual
python -m tests.manual_tests.test_difficulty_manual
python -m tests.manual_tests.test_board_manual
python -m tests.manual_tests.test_player_manual
python -m tests.manual_tests.test_scoring_manual
python -m tests.manual_tests.test_game_manual
python -m tests.manual_tests.test_persistence_manual
python -m tests.manual_tests.test_integration
```

## Project Structure

```text
memory_match_game/
│
├── main.py
├── README.md
├── .gitignore
│
├── docs/
│   ├── AI_LOG.md
│   └── DESIGN.md
│
├── memory_match/
│   ├── __init__.py
│   ├── core/
│   │   ├── card.py
│   │   ├── board.py
│   │   ├── difficulty.py
│   │   ├── game.py
│   │   ├── player.py
│   │   └── scoring.py
│   │
│   ├── gui/
│   │   └── __init__.py
│   │
│   └── persistence/
│       └── results_manager.py
│
└── tests/
    ├── __init__.py
    └── manual_tests/
        ├── test_card_manual.py
        ├── test_difficulty_manual.py
        ├── test_board_manual.py
        ├── test_player_manual.py
        ├── test_scoring_manual.py
        ├── test_game_manual.py
        ├── test_persistence_manual.py
        └── test_integration.py
```

## Project Architecture

The project separates game logic from the user interface and data persistence:

- **Core:** Handles the game rules, objects, states, and scoring.
- **Persistence:** Handles saving and loading game results in JSON format.
- **GUI:** Reserved for the upcoming Tkinter interface.
- **Tests:** Contains manual tests for individual components and overall game functionality.
- **Docs:** Contains project design and AI usage documentation.

The core game logic is independent of the GUI and file-handling operations.