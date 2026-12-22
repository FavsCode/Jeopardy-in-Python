import tkinter as tk
from random import randint

import pytest

from gui import app


@pytest.fixture
def root(monkeypatch):
    window = tk.Tk()
    window.withdraw()

    # Temporarily overriding the og file's globals
    monkeypatch.setattr(app, "root", window)
    monkeypatch.setattr(app, "buttons", {})
    yield window

    # Window possibly already destroyed in test_check_done()
    try:
        window.destroy()
    except tk.TclError:
        pass

@pytest.fixture
def setup(root):
    TEAMS = [i for i in range(1, randint(2, 6) + 1)]
    TEAM_TURN = randint(1, 100)
    SCORES = {}
    for i in TEAMS:
        SCORES[f"Team {i}"] = tk.IntVar(master=root, value=randint(0, 5000))

    print(f"Team turn: {TEAM_TURN}. TEAMS: {TEAMS}.")
    print(f"Scores: {[i for i in SCORES]}, {[i.get() for i in SCORES.values()]}")

    return TEAMS, TEAM_TURN, SCORES
