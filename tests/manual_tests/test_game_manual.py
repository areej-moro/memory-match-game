from memory_match.core.game import Game
from memory_match.core.player import Player
from memory_match.core.difficulty import Difficulty
from memory_match.core.card import Card

player = Player("Sarah")
game = Game(player, Difficulty.EASY)

# Use predictable card positions for testing
values = [0, 1, 0, 1, 2, 2, 3, 3, 4, 4, 5, 5]
game.board.cards = [Card(value) for value in values]

print("Player:", game.player.name)
print("Difficulty:", game.difficulty.name)

# Test a matching pair
print("\nSelecting cards 0 and 2:")
print(game.select_card(0))
print(game.select_card(2))

print("Attempts:", game.attempts)
print("Matched pairs:", game.matched_pairs)

# Test a mismatching pair
print("\nSelecting cards 1 and 4:")
print(game.select_card(1))
print(game.select_card(4))

print("Waiting:", game.is_waiting)

# Hide mismatched cards
game.hide_mismatched_cards()

print("Waiting after hiding:", game.is_waiting)


# Test restart
game.restart()

print("\nAfter restart:")
print("Attempts:", game.attempts)
print("Matched pairs:", game.matched_pairs)
print("Completed:", game.is_completed)