from memory_match.core.board import Board
from memory_match.core.difficulty import Difficulty

board = Board(Difficulty.EASY)

print("Number of cards:", len(board.cards))

print("\nShuffled cards:")
for card in board.cards:
    print(card.value, end=" ")

print("\n\nResetting board...")
board.reset()

print("Number of cards after reset:", len(board.cards))