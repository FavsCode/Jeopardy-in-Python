"""scoreboard.py - The technical and visual score logic of Jeopardy! in Python."""

import math
import tkinter as tk


def open_scoreboard(
    root: tk.Tk, teams: list[int], scores: dict[str, tk.IntVar]
) -> None:
    """A function to open the scoreboard of Jeopardy!

    Args:
        root (tk.Tk): The root window.
        teams (list[int]): The number of teams in play.
        scores (dict[str, tk.IntVar]): Each team's score.
    """
    # Create a secondry window linked to the main root window
    scoreboard = tk.Toplevel(root)
    scoreboard.protocol(
        "WM_DELETE_WINDOW", lambda: None
    )  # Don't allow the window to close
    scoreboard.title("Scoreboard")
    columns = min(3, len(teams)) or 1
    rows = math.ceil(len(teams) / columns)
    scoreboard.geometry(f"{columns * 320}x{rows * 180}")
    scoreboard.attributes("-topmost", True)

    # Make the grid
    for row in range(rows):
        scoreboard.rowconfigure(row, weight=1)
    for column in range(columns):
        scoreboard.columnconfigure(column, weight=1)

    # Make the incrementable score display
    for index, team in enumerate(teams):
        row, column = divmod(index, columns)

        score = scores[f"Team {team}"]

        display = tk.StringVar(master=scoreboard, value=f"Team {team}\n{score.get()}")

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
            textvariable=display,
        )

        label.grid(row=row, column=column, sticky="nsew")  # Keep out of loop

        def resize_label(event, label=label):
            # Keep the two-line score readable as its grid cell changes size.
            font_size = max(10, min(35, int(min(event.width, event.height) / 5)))
            label.configure(font=("Bahnschrift SemiBold Condensed", font_size, "bold"))

        label.bind("<Configure>", resize_label)
