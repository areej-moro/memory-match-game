"""Scoring formula. See docs/DESIGN.md for examples."""

class Scoring:
    POINTS_PER_PAIR = 100
    PENALTY_PER_MISTAKE = 10
    PENALTY_PER_SECOND = 1

    @staticmethod
    def calculate_score(matched_pairs, attempts, elapsed_time):
        failed_attempts = attempts - matched_pairs

        score = (
            matched_pairs * Scoring.POINTS_PER_PAIR
            - failed_attempts * Scoring.PENALTY_PER_MISTAKE
            - elapsed_time * Scoring.PENALTY_PER_SECOND
        )

        return max(0, score)