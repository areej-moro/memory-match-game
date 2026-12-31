from memory_match.core.scoring import Scoring

score = Scoring.calculate_score(
    matched_pairs=6,
    attempts=9,
    elapsed_time=30
)

print("Final score:", score)