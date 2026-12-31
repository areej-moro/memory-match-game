
import os

from memory_match.core.player import Player
from memory_match.core.difficulty import Difficulty
from memory_match.core.game import Game
from memory_match.persistence.results_manager import ResultsManager


TEST_FILE = "test_results.json"

# Create a ResultsManager using a separate test file
manager = ResultsManager(TEST_FILE)

# Remove an old test file if it exists
if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)


# 1. Test loading when the file does not exist
print("1. Testing missing file:")
results = manager.load_results()
print("Loaded results:", results)


# 2. Create and complete a game
print("\n2. Creating a completed game:")

player = Player("Sarah")
game = Game(player, Difficulty.EASY)

# Complete all pairs
values = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]

from memory_match.core.card import Card
game.board.cards = [Card(value) for value in values]

for first, second in [
    (0, 1),
    (2, 3),
    (4, 5),
    (6, 7),
    (8, 9),
    (10, 11)
]:
    game.select_card(first)
    game.select_card(second)

print("Game completed:", game.is_completed)


# 3. Test saving
print("\n3. Testing saving:")
manager.save_result(game)
print("Result saved!")


# 4. Test loading saved results
print("\n4. Testing loading:")
results = manager.load_results()

for result in results:
    print(result)

assert len(results) == 1
assert results[0]["player_name"] == "Sarah"
assert results[0]["difficulty"] == "EASY"

print("Loading test passed!")


# 5. Test saving another result without deleting the first
print("\n5. Testing multiple results:")

player2 = Player("Mona")
game2 = Game(player2, Difficulty.EASY)
game2.board.cards = [Card(value) for value in values]

for first, second in [
    (0, 1),
    (2, 3),
    (4, 5),
    (6, 7),
    (8, 9),
    (10, 11)
]:
    game2.select_card(first)
    game2.select_card(second)

manager.save_result(game2)

results = manager.load_results()

print("Total saved results:", len(results))
assert len(results) == 2

print("Multiple results test passed!")


# 6. Test rejecting incomplete games
print("\n6. Testing incomplete game:")

incomplete_game = Game(Player("Ali"), Difficulty.EASY)

try:
    manager.save_result(incomplete_game)
except ValueError as error:
    print("Correctly rejected:", error)
else:
    raise AssertionError("Incomplete game should not be saved.")


# 7. Test corrupted JSON
print("\n7. Testing corrupted JSON:")

with open(TEST_FILE, "w") as file:
    file.write("invalid json content")

results = manager.load_results()

print("Loaded results from corrupted file:", results)
assert results == []

print("Corrupted file test passed!")


# Clean up the test file
os.remove(TEST_FILE)

print("\nAll persistence manual tests completed!")
