'''scoreboard.py - The technical and visual score logic of Jeopardy! in Python.'''
import tkinter as tk


def open_scoreboard(root, teams: list[int]) -> None:
    """A function to open the scoreboard of Jeopardy!"""
    # Create a secondry window linked to the main root window
    global teamm
    teamm = teams.copy()

    scoreboard = tk.Toplevel(root)
    scoreboard.protocol("WM_DELETE_WINDOW", lambda: None) # Don't allow the window to close
    scoreboard.title("Scoreboard")
    scoreboard.geometry("640x360")
    scoreboard.attributes("-topmost", True)

    # Add widgets to the scoreboard by passing it as the parent

    for row in range(2):
        scoreboard.rowconfigure(row, weight=1)
        for column in range(3):
            scoreboard.columnconfigure(column, weight=1)
            if row == 0:
                bg = "#060ce9"
                fg = "#E5E5E5"
                if row + 1 + column > len(teams):
                    bg = "#3c3fb3"
                    fg = "#C2C2C2"

                label = tk.Label(
                    scoreboard,
                    background=bg,
                    borderwidth=4,
                    relief="solid",
                    font=("Bahnschrift SemiBold Condensed", 35, "bold"),
                    fg=fg,
                    text=f"Team {row + 1 + column}\n0",  # So row 0, column one would be is 2
                )
            else:
                bg = "#060ce9"
                fg = "#E5E5E5"
                if row + 1 + column + 2 > len(teams):
                    bg = "#3c3fb3"
                    fg = "#C6CBD0"

                label = tk.Label(
                    scoreboard,
                    background=bg,
                    borderwidth=4,
                    relief="solid",
                    font=("Bahnschrift SemiBold Condensed", 35, "bold"),
                    fg=fg,
                    text=f"Team {row + 1 + column + 2}\n0",  # So row 1, column one would be is 5
                )

            label.grid(row=row, column=column, sticky="nsew")