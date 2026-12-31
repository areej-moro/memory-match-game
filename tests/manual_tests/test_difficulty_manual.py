from memory_match.core.difficulty import Difficulty

for difficulty in Difficulty:
    print("\nDifficulty:", difficulty.name)
    print("Rows:", difficulty.rows)
    print("Columns:", difficulty.columns)
    print("Total cards:", difficulty.total_cards)
    print("Total pairs:", difficulty.total_pairs)