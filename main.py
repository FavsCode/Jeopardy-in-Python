"""main.py - Command-line setup and entry point for the Jeopardy! game."""

from gui.app import run
from memory import (
    BOARD_COLUMNS,
    BOARD_ROWS,
    load_header_set,
    load_question_set,
    save_header_set,
    save_question_set,
)


def ask_yes_no(prompt: str) -> bool:
    """Return True for yes and False for no, reprompting on invalid input.

    Args:
        prompt (str): The answer of the user to the prompt.

    Returns:
        bool: Whether the user answered 'yes' (True) or 'no' (False)
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter y or n.")


def main() -> None:
    """Collect game setup and launch the board. The entrypoint of Jeopardy! in Python."""
    saved_headers = load_header_set()
    if saved_headers is not None and ask_yes_no(
        "Would you like to use last round's headers (y) or create your own (n)? "
    ):
        headers = saved_headers
    else:
        print("There are 6 columns.")
        headers = [input(f"Category {i + 1}/6: ").strip() for i in range(BOARD_COLUMNS)]
    save_header_set(headers)

    saved_questions = load_question_set()
    if len(saved_questions) == BOARD_ROWS * BOARD_COLUMNS and ask_yes_no(
        "Would you like to use last round's questions (y) or create your own (n)? "
    ):
        questions = saved_questions
    else:
        questions = {}
        for row in range(1, BOARD_ROWS + 1):
            for column in range(BOARD_COLUMNS):
                print(f"Category: {headers[column]}, clue {row}")
                prompt = input("Question: ").strip()
                answer = input("Answer: ").strip()
                questions[(row, column)] = (prompt, answer)
    save_question_set(questions)

    while True:
        try:
            team_count = int(
                input("How many teams would you like to play with (2–6)? ")
            )
        except ValueError:
            print("Please enter a whole number from 2 to 6.")
            continue
        if 2 <= team_count <= 6:
            break
        print("Please choose between 2 and 6 teams.")

    run(list(range(1, team_count + 1)), questions)


if __name__ == "__main__":
    main()
