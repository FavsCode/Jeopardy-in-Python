import tkinter as tk

from gui import app, question

ROW, COL = 1, 1

def test_question_closes(root, monkeypatch, setup):
    TEAMS, TEAM_TURN, SCORES = setup
    buttons = {}
    for row in range(1, 6): 
        for column in range(6):
            button = tk.Button(root, text=f"${(row) * 200}")
            buttons[(row, column)] = button
            button.grid(row=row, column=column)

    app.open_turn(TEAMS, TEAM_TURN) # open_turn intiializes num_turn
    monkeypatch.setattr(target=app, name="num_turn", value=tk.IntVar(root, TEAM_TURN))
    existing_widgets = set(root.winfo_children())

    close_func = question.open_question(root=root, 
                           teams=TEAMS, 
                           questions={(1, 1): ("question", "answer")},
                           team_turn=TEAM_TURN, 
                           scores=SCORES, 
                           buttons=buttons, 
                           row=ROW, 
                           column=COL, 
                           on_close=lambda: app.question_closed(SCORES))
    
    new_widgets = [
        widget for widget in root.winfo_children()
        if isinstance(widget, tk.Toplevel)
        and widget not in existing_widgets
    ]

    assert len(new_widgets) == 1 # Only the question window was created
    question_window = new_widgets[0]

    close_func()

    assert question_window.winfo_exists() == 0

def test_button_disables(root, setup):
    TEAMS, TEAM_TURN, SCORES = setup
    buttons = {}
    for row in range(1, 6): 
        for column in range(6):
            button = tk.Button(root, text=f"${(row) * 200}")
            buttons[(row, column)] = button
            button.grid(row=row, column=column)

    question.open_question(root=root, 
                           questions={(1, 1): ("question", "answer")},
                           teams=TEAMS, 
                           team_turn=TEAM_TURN, 
                           scores=SCORES, 
                           buttons=buttons, 
                           row=ROW, 
                           column=COL, 
                           on_close=lambda: app.question_closed(SCORES))
    
    assert buttons[(ROW, COL)].cget("state") == tk.DISABLED