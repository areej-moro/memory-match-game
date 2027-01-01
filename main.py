
from memory_match.core.player import Player
from memory_match.core.difficulty import Difficulty
from memory_match.core.game import Game
from memory_match.persistence.results_manager import ResultsManager


def display_board(game):
    columns = game.difficulty.columns

    print("\n========== BOARD ==========")

    for index, card in enumerate(game.board.cards):
        if card.state.value == "matched":
            display = str(card.value)
        elif card.state.value == "revealed":
            display = str(card.value)
        else:
            display = "?"

        print(f"{index:2}: [{display:^3}]", end="  ")

        if (index + 1) % columns == 0:
            print()

    print("===========================")


def main():
    print("===== MEMORY MATCH GAME =====")

    # 1. Get player information
    while True:
        try:
            name = input("\nEnter your name: ")
            player = Player(name)
            break
        except ValueError as error:
            print(error)

    # 2. Select difficulty
    difficulties = {
        "1": Difficulty.EASY,
        "2": Difficulty.MEDIUM,
        "3": Difficulty.HARD
    }

    print("\nSelect difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    while True:
        choice = input("Your choice: ")

        if choice in difficulties:
            difficulty = difficulties[choice]
            break

        print("Invalid choice. Try again.")

    # 3. Create game and persistence manager
    game = Game(player, difficulty)
    results_manager = ResultsManager()

    print(f"\nWelcome, {player.name}!")
    print(f"Difficulty: {difficulty.name}")
    print(f"Total pairs: {difficulty.total_pairs}")

    # 4. Main gameplay loop
    while not game.is_completed:

        display_board(game)

        print(f"\nAttempts: {game.attempts}")
        print(f"Matched pairs: {game.matched_pairs}")
        print(f"Remaining pairs: {game.remaining_pairs}")
        print(f"Elapsed time: {game.get_elapsed_time()} seconds")
        print(f"Current score: {game.calculate_score()}")

        try:
            first = int(input("\nSelect first card position: "))
            result = game.select_card(first)

            if result == "ignored":
                print("This card cannot be selected.")
                continue

            display_board(game)

            # Ask only for the second card again until it is valid,
            # because the first card is already selected.
            while True:
                try:
                    second = int(input("\nSelect second card position: "))
                    result = game.select_card(second)

                    if result != "ignored":
                        break

                    print("This card cannot be selected.")

                except ValueError:
                    print("Please enter a valid card number.")

                except IndexError as error:
                    print(error)

            if result == "match":
                print("\nGreat! You found a matching pair.")

            elif result == "mismatch":
                print("\nNot a match!")

                display_board(game)

                input("Press Enter to hide the cards...")
                game.hide_mismatched_cards()

            elif result == "completed":
                print("\nCongratulations! You completed the game.")

        except ValueError:
            print("Please enter a valid card number.")

        except IndexError as error:
            print(error)

    # 5. Display final results
    print("\n===== GAME COMPLETED =====")
    print("Player:", player.name)
    print("Difficulty:", difficulty.name)
    print("Attempts:", game.attempts)
    print("Matched pairs:", game.matched_pairs)
    print("Completion time:", game.get_elapsed_time(), "seconds")
    print("Final score:", game.calculate_score())

    # 6. Save result
    try:
        results_manager.save_result(game)
        print("\nGame result saved successfully!")
    except (OSError, ValueError) as error:
        print("Could not save game result:", error)

    print("\nThank you for playing!")


if __name__ == "__main__":
    main()
