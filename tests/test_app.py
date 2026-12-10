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
    yield window

    # Window possibly already destroyed in test_check_done()
    try:
        window.destroy()
    except tk.TclError:
        pass

@pytest.fixture
def setup(root):
    global TEAMS, TEAM_TURN, SCORES
    TEAMS = [i for i in range(1, randint(2, 6) + 1)]
    TEAM_TURN = randint(1, 100)
    SCORES = {}
    for i in TEAMS:
        SCORES[f"Team {i}"] = tk.IntVar(master=root, value=randint(0, 5000))

    print(f"Team turn: {TEAM_TURN}. TEAMS: {TEAMS}.")
    print(f"Scores: {[i for i in SCORES]}, {[i for i in SCORES.values()]}")


def test_turn_display(setup):
    win_turn = app.open_turn(teams=TEAMS, team_turn=TEAM_TURN)

    for widget in win_turn.winfo_children():
        if isinstance(widget, tk.Label):
            assert f"Team {TEAM_TURN % len(TEAMS) + 1}" == win_turn.getvar(widget.cget("textvariable"))

def test_turn_incrementation(root, setup, monkeypatch):
    scores_copy = {
    team: tk.IntVar(master=root, value=score.get())
    for team, score in SCORES.items()
}   
    app.open_turn(TEAMS, TEAM_TURN) # open_turn intiializes num_turn
    monkeypatch.setattr(target=app, name="num_turn", value=tk.IntVar(root, TEAM_TURN))
    app.question_closed(scores_copy)

    assert app.num_turn.get() == TEAM_TURN+1
    assert app.vis_turn.get() == f"Team {app.num_turn.get() % len(SCORES) + 1}" # By now, theoretically, app.num_turn.get() is verified as correct

def test_check_done(setup, root):
    app.disable_all_buttons() # The check_done function checks if all buttons are disabled
    app.check_done(SCORES)

    # Hide the window
    for widget in root.winfo_children():
        if isinstance(widget, tk.Toplevel):
            widget.withdraw()

    root.mainloop() # Allows Tkinter time to pass

    # Check if the window was destroyed
    try:
        root.winfo_exists()
    except tk.TclError:
        print(":)")
    else:
        pytest.fail(":(")
