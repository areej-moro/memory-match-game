
import json


class ResultsManager:
    def __init__(self, file_path="results.json"):
        self.file_path = file_path

    def save_result(self, game):
        if not game.is_completed:
            raise ValueError("Cannot save an incomplete game.")

        result = {
            "player_name": game.player.name,
            "difficulty": game.difficulty.name,
            "attempts": game.attempts,
            "elapsed_time": game.get_elapsed_time(),
            "score": game.calculate_score()
        }

        results = self.load_results()
        results.append(result)

        with open(self.file_path, "w") as file:
            json.dump(results, file, indent=4)

    def load_results(self):
        try:
            with open(self.file_path, "r") as file:
                results = json.load(file)

                if isinstance(results, list):
                    return results

                return []

        except (FileNotFoundError, json.JSONDecodeError):
            return []
