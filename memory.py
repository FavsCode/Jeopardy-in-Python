"""memory.py - CSV persistence for Jeopardy! categories and clues."""

import csv
from pathlib import Path

BOARD_ROWS = 5
BOARD_COLUMNS = 6
QUESTION_FILE = Path("questions.csv")
HEADER_FILE = Path("dictionary.csv")


def save_question_set(
    questions: dict[tuple[int, int], tuple[str, str]],
    path: str | Path = QUESTION_FILE,
) -> None:
    """Save board clues and answers for the next round."""
    with Path(path).open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("row", "column", "question", "answer"))
        for (row, column), (question, answer) in sorted(questions.items()):
            writer.writerow((row, column, question, answer))


def load_question_set(
    path: str | Path = QUESTION_FILE,
) -> dict[tuple[int, int], tuple[str, str]]:
    """Load a saved board, or return an empty board if the file is absent or invalid."""
    questions: dict[tuple[int, int], tuple[str, str]] = {}
    try:
        with Path(path).open(newline="", encoding="utf-8") as file:
            for item in csv.DictReader(file):
                row, column = int(item["row"]), int(item["column"])
                if 1 <= row <= BOARD_ROWS and 0 <= column < BOARD_COLUMNS:
                    questions[(row, column)] = (item["question"], item["answer"])
    except (OSError, KeyError, ValueError, csv.Error, TypeError):
        return {}
    return questions


def save_header_set(headers: list[str], path: str | Path = HEADER_FILE) -> None:
    """Save category names for the next round."""
    with Path(path).open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("category",))
        writer.writerows((header,) for header in headers)


def load_header_set(path: str | Path = HEADER_FILE) -> list[str] | None:
    """Load six saved category names, if available."""
    try:
        with Path(path).open(newline="", encoding="utf-8") as file:
            headers = [row["category"] for row in csv.DictReader(file)]
        return headers if len(headers) == BOARD_COLUMNS else None
    except (OSError, KeyError, csv.Error, TypeError):
        return None
