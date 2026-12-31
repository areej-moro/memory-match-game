from memory_match.core.player import Player
from memory_match.core.difficulty import Difficulty
from memory_match.core.game import Game
from memory_match.core.card import Card

# 1. Create player
player = Player("Sarah")

# 2. Select difficulty
difficulty = Difficulty.EASY

# 3. Create game
game = Game(player, difficulty)

print("Player:", game.player.name)
print("Difficulty:", game.difficulty.name)

# 4. Check board
print("Total cards:", len(game.board.cards))
print("Total pairs:", game.remaining_pairs)

# 5. Make card positions predictable
values = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
game.board.cards = [Card(value) for value in values]

# 6. Complete the game by matching all pairs
for first, second in [
    (0, 1),
    (2, 3),
    (4, 5),
    (6, 7),
    (8, 9),
    (10, 11)
]:
    game.select_card(first)
    result = game.select_card(second)

print("\nGame completed!")
print("Result:", result)
print("Attempts:", game.attempts)
print("Matched pairs:", game.matched_pairs)
print("Remaining pairs:", game.remaining_pairs)
print("Elapsed time:", game.get_elapsed_time())
print("Final score:", game.calculate_score())

assert game.is_completed
assert game.matched_pairs == 6
assert game.remaining_pairs == 0

print("\nIntegration test passed!")