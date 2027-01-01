"""app.py - The main visual application of Jeopardy! in Python"""

import tkinter as tk

from .question import open_question
from .scoreboard import open_scoreboard


def open_turn(teams: list[int], team_turn: int) -> tk.Toplevel:
    """Opens the Turn window that displays and cycles the current team's turn.

    Args:
        teams (list[int]): The amount of teams in play.
        team_turn (int): The current turn in integers (starting at 0)

    Returns:
        tk.Toplevel: The turn window itself (for testing)
    """

    # Setup
    win_turn = tk.Toplevel(root)
    win_turn.attributes("-topmost", True)

    width = 320
    length = 100

    win_turn.geometry(str(width) + "x" + str(length))
    win_turn.configure(background="#060ce9")

    win_turn.protocol("WM_DELETE_WINDOW", lambda: None)  # The window cannot be closed

    # (numerical/visual) Turn management logic
    global num_turn, vis_turn  # Idk how else to solve the problem of the turn-based dependencies
    num_turn = tk.IntVar(master=root, value=team_turn)  # IntVar semi-auto increments
    vis_turn = tk.StringVar(
        master=root, value=f"Team {num_turn.get() % len(teams) + 1}"
    )  # Loops back around the team selector once the current turn exceeds the # of teams

    vis_turn_label = tk.Label(
        win_turn,
        textvariable=vis_turn,
        background="#060ce9",
        font=("Bahnschrift SemiBold Condensed", 35),
        fg="#D9D9D9",
    )
    vis_turn_label.pack(anchor="center")

    return win_turn


def question_closed(scores: dict[str, tk.IntVar]) -> None:
    """Score incrementation and cleared-board checking on each question's close.

    Args:
        scores (dict[str, tk.IntVar]): Each team and their current score.
    """
    num_turn.set(num_turn.get() + 1)
    vis_turn.set(f"Team {num_turn.get() % len(scores) + 1}")
    check_done(scores)


def check_done(scores: dict[str, tk.IntVar]) -> None:
    """Checks if the board is cleared.

    Args:
        scores (dict[str, tk.IntVar]): Each team and their current score.
    """
    if buttons and all(
        button.cget("state") == tk.DISABLED for button in buttons.values()
    ):
        done = tk.Toplevel(root)

        done.title("DONE!")
        done.configure(background="#060ce9")
        done.state("zoomed")

        done_text = tk.Label(
            done,
            bg="#060ce9",
            fg="#E1B530",
            font=("Candara", 105),
            text="All Done!",
        )

        # Caclulate the winning team.
        winning_team = max(scores, key=lambda team: scores[team].get())
        winning_team_text = tk.Label(
            done,
            bg="#060ce9",
            fg="#E1B530",
            font=("Candara", 70),
            text=f"\n{winning_team} won!\nAt {scores[winning_team].get()} points!",
        )

        done_text.pack()
        winning_team_text.pack()

        root.after(  # type:ignore
            10000,
            root.destroy,  # type:ignore root will not be None when the program is run
        )  # After 5 seconds of the "Done" screen, end the program


def disable_all_buttons() -> None:
    """A helper function to quickly disable all of the buttons for testing."""
    for button in buttons.values():
        button.config(state=tk.DISABLED)


root = None
buttons = {}


def run(teams: list[int], questions: dict[tuple[int, int], tuple[str, str]]) -> None:
    """Begin the board checking loop and run the program.

    Args:
        teams (list[int]): The amount of teams in play.
        questions (dict[tuple[int, int], tuple[str, str]]): Each question's coordinates on the board (in rows and columns) along with it's q/a.
    """
    # Setting the main window properties
    global root, buttons  # VERY IMPORTANT.
    root = tk.Tk()

    root.title("Jeopardy! in Python")
    root.configure(background="#060ce9")
    root.state("zoomed")

    # Adding and configuring the header row
    root.rowconfigure(0, weight=1, minsize=100)  # Minsize set to avoid squishing

    for i in range(6):
        root.columnconfigure(
            i, weight=1
        )  # Stretch the grid into proportion by ensuring all extra column space is allocated to the widgets

        label = tk.Label(
            root,
            background="#060ce9",
            borderwidth=4,
            relief="solid",
            font=("Bahnschrift SemiBold Condensed", 35),
            fg="#D9D9D9",
            text=i + 1,
        )
        label.grid(row=0, column=i, sticky="nsew")

    # Making the buttons
    buttons = {}
    for row in range(1, 6):  # Starting on row 1 (the row below the header row)!
        root.rowconfigure(row, weight=1)

        for column in range(6):
            button = tk.Button(
                root,
                command=lambda r=row, c=column: open_question(
                    root=root,  # type: ignore root won't be None
                    teams=teams,
                    team_turn=num_turn.get(),
                    scores=scores,
                    buttons=buttons,
                    row=r,
                    column=c,
                    questions=questions,
                    on_close=lambda: question_closed(scores),
                ),
                background="#060ce9",
                padx=0,
                pady=0,
                borderwidth=3,
                relief="solid",
                font=("Bahnschrift SemiBold Condensed", 70, "bold"),
                fg="#E1B530",
                text=f"${(row) * 200}",  # So row 0 is $200 and so on...
            )
            buttons[(row, column)] = button
            button.grid(row=row, column=column, sticky="nsew")

    # Initialize the scores
    scores = {}
    for i in teams:
        scores[f"Team {i}"] = tk.IntVar(master=root, value=0)  # Starting at team 1

    # Final initializations p.s. open_turn intializes num_turn, which open_scorenboard needs
    open_turn(
        teams=teams, team_turn=0
    )  # The modulo in open_turn will loop back to one eventually, causing the repeated +1 logic.
    open_scoreboard(
        root, teams=teams, scores=scores
    )  # The inital functions also initialize the root. Score possibly unbound?
    root.mainloop()
