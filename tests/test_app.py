import tkinter as tk

import pytest

from gui import app


def test_turn_display(setup: tuple[list[int], int, dict[str, tk.IntVar]]):
    TEAMS, TEAM_TURN, _ = setup
    win_turn = app.open_turn(teams=TEAMS, team_turn=TEAM_TURN)

    for widget in win_turn.winfo_children():
        if isinstance(widget, tk.Label):
            assert f"Team {TEAM_TURN % len(TEAMS) + 1}" == win_turn.getvar(
                widget.cget("textvariable")
            )


def test_turn_incrementation(
    root: tk.Tk,
    monkeypatch: pytest.MonkeyPatch,
    setup: tuple[list[int], int, dict[str, tk.IntVar]],
):
    TEAMS, TEAM_TURN, SCORES = setup
    scores_copy = {
        team: tk.IntVar(master=root, value=score.get())
        for team, score in SCORES.items()
    }
    app.open_turn(TEAMS, TEAM_TURN)  # open_turn intiializes num_turn
    monkeypatch.setattr(target=app, name="num_turn", value=tk.IntVar(root, TEAM_TURN))
    app.question_closed(scores_copy)

    assert app.num_turn.get() == TEAM_TURN + 1
    assert (
        app.vis_turn.get() == f"Team {app.num_turn.get() % len(SCORES) + 1}"
    )  # By now, theoretically, app.num_turn.get() is verified as correct


def test_check_done(root: tk.Tk, setup: tuple[list[int], int, dict[str, tk.IntVar]]):
    _, _, SCORES = setup
    app.buttons = {
        (row, column): tk.Button(root, state=tk.DISABLED)
        for row in range(1, 6)
        for column in range(6)
    }
    app.disable_all_buttons()  # The check_done function checks if all buttons are disabled
    app.check_done(SCORES)

    # Hide the window
    for widget in root.winfo_children():
        if isinstance(widget, tk.Toplevel):
            widget.withdraw()

    # Let Tkinter time pass
    root.mainloop()

    with pytest.raises(tk.TclError):
        root.winfo_exists()
