import random
import tkinter as tk

import pytest

from gui import app

TEAMS = [i for i in range(1, random.randint(2, 6) + 1)]

@pytest.fixture
def root():
    window = tk.Tk()
    window.withdraw()

    yield window

    # Window possibly already destroyed in test_check_done
    try:
        window.destroy()
    except tk.TclError:
        pass

def test_open_turn_inital_display(root):
    team_turn = random.randint(1, 100)
    win_turn = app.open_turn(teams=TEAMS, team_turn=team_turn)

    for widget in win_turn.winfo_children():
        if isinstance(widget, tk.Label):
            print(f"Team turn: {team_turn}. TEAMS: {TEAMS}.") # Allows for further traceback in the case of test failure
            assert f"Team {team_turn % len(TEAMS) + 1}" == win_turn.getvar(widget.cget("textvariable"))

def test_check_done(root, monkeypatch):
    buttons = {}
    for i in range(1, 6):
        button = tk.Button(
            root
        )
        button.config(state=tk.DISABLED)
        buttons[i] = button
        button.pack()

    # Temporarily overriding the og file's globals
    monkeypatch.setattr(app, "root", root)
    monkeypatch.setattr(app, "buttons", buttons)

    app.check_done()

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