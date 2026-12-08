'''scoreboard.py - The technical and visual score logic of Jeopardy! in Python.'''
import tkinter as tk


def open_scoreboard(root, teams: list[int], scores:dict[str, tk.IntVar]) -> None:
    """A function to open the scoreboard of Jeopardy!"""
    # Create a secondry window linked to the main root window
    scoreboard = tk.Toplevel(root)
    scoreboard.protocol("WM_DELETE_WINDOW", lambda: None) # Don't allow the window to close
    scoreboard.title("Scoreboard")
    scoreboard.geometry("640x360")
    scoreboard.attributes("-topmost", True)

    # Make the grid
    for row in range(2):
        scoreboard.rowconfigure(row, weight=1)
    for column in range(3):
        scoreboard.columnconfigure(column, weight=1)

    # Make the incrementable score display
    for index, team in enumerate(teams):
        row, column = divmod(index, 3)

        score = scores[f"Team {team}"]

        display = tk.StringVar(
            master=scoreboard,
            value=f"Team {team}\n{score.get()}"
        )

        def update_display(*_args, score=score, display=display, team=team):
            display.set(f"Team {team}\n${score.get()}")

        score.trace_add("write", update_display)

        label = tk.Label(
            scoreboard,
            background="#060ce9",
            borderwidth=4,
            relief="solid",
            font=("Bahnschrift SemiBold Condensed", 35, "bold"),
            fg="#E5E5E5",
            textvariable=display
        )

        label.grid(row=row, column=column, sticky="nsew") # Keep out of loop
