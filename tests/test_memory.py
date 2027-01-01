"""Tests for CSV persistence of question boards and category names."""

from pathlib import Path

import pytest

from memory import (
    load_header_set,
    load_question_set,
    save_header_set,
    save_question_set,
)


def test_question_set_round_trip(tmp_path: Path):
    path = tmp_path / "questions.csv"
    questions = {
        (1, 0): ("A clue, with a comma", "An answer"),
        (5, 5): ("Final clue", "Final answer"),
    }

    save_question_set(questions, path)

    assert load_question_set(path) == questions


def test_question_set_loads_empty_when_file_is_missing(tmp_path: Path):
    assert load_question_set(tmp_path / "missing.csv") == {}


def test_question_set_ignores_out_of_board_coordinates(tmp_path: Path):
    path = tmp_path / "questions.csv"
    path.write_text(
        "row,column,question,answer\n0,0,Invalid row,Answer\n"
        "1,6,Invalid column,Answer\n1,0,Valid clue,Answer\n",
        encoding="utf-8",
    )

    assert load_question_set(path) == {(1, 0): ("Valid clue", "Answer")}


def test_question_set_returns_empty_for_malformed_csv(tmp_path: Path):
    path = tmp_path / "questions.csv"
    path.write_text("not,the,expected,columns\n1,0,clue,answer\n", encoding="utf-8")

    assert load_question_set(path) == {}


def test_header_set_round_trip(tmp_path: Path):
    path = tmp_path / "categories.csv"
    headers = [f"Category {number}" for number in range(1, 7)]

    save_header_set(headers, path)

    assert load_header_set(path) == headers


@pytest.mark.parametrize("headers", [[], ["One"], ["A", "B", "C", "D", "E", "F", "G"]])
def test_header_set_rejects_wrong_number_of_categories(
    tmp_path: Path, headers: list[str]
):
    path = tmp_path / "categories.csv"
    save_header_set(headers, path)

    assert load_header_set(path) is None


def test_header_set_loads_none_when_file_is_missing(tmp_path: Path):
    assert load_header_set(tmp_path / "missing.csv") is None
