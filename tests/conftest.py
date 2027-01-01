import tkinter as tk
from collections.abc import Generator
from random import randint

import pytest

from gui import app


@pytest.fixture
def root(monkeypatch: pytest.MonkeyPatch) -> Generator[tk.Tk, None, None]:
    # print("CREATING ROOT")
    window = tk.Tk()
    # print("ROOT CREATED")

    window.withdraw()

    monkeypatch.setattr(app, "root", window)
    monkeypatch.setattr(app, "buttons", {})

    yield window

    # print("DESTROYING ROOT")
    try:
        window.destroy()
    except tk.TclError:
        pass

@pytest.fixture
def setup(root: tk.Tk) -> tuple[list[int], int, dict[str, tk.IntVar]]:
    TEAMS = [i for i in range(1, randint(2, 6) + 1)]
    TEAM_TURN = randint(1, 100)
    SCORES = {}
    for i in TEAMS:
        SCORES[f"Team {i}"] = tk.IntVar(master=root, value=randint(0, 5000))

    print(f"Team turn: {TEAM_TURN}. TEAMS: {TEAMS}.")
    print(f"Scores: {[i for i in SCORES]}, {[i.get() for i in SCORES.values()]}")

    return TEAMS, TEAM_TURN, SCORES
