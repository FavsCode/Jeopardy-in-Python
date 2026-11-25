"""gui.py - The graphics generation of Jeopardy! in Python."""

import tkinter as tk
from time import sleep


def open_scoreboard(teams: list[int]) -> None:
    """A function to open the scoreboard of Jeopardy!"""
    # Create a secondary window linked to the main root window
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


def open_question(row: int, column: int) -> None:
    """A function to open questions after button clicks and increment the score accordingly."""
    def exit_question():
        question.destroy()
        turn.set(turn.get()+1)
        visual_turn.set(f"Team {turn.get() % len(teamm) + 1}")

    global score
    # Disable the button after use
    buttons[(row, column)].config(state=tk.DISABLED)
    score += int(buttons[(row, column)].cget("text").strip("$"))
    question = tk.Toplevel(root)
    question.protocol("WM_DELETE_WINDOW", exit_question) # Closing the window with the X still changes the current team

    question.title("QUESTION")
    question.configure(background="#060ce9")
    question.state("zoomed")

    exit_button = tk.Button(
        question,
        command=exit_question,
        background="#060ce9",
        borderwidth=2,
        relief="solid",
        font=("Candara", 35),
        fg="#E1B530",
        text="Exit",
    )
    exit_button.pack(side="bottom", anchor="e", ipadx=15)


def open_turns(teams:list[int], team_turn:int) -> None:
    turns = tk.Toplevel(root)
    turns.protocol("WM_DELETE_WINDOW", lambda: None) # The window cannot be closed
    turns.title("Turn")
    turns.geometry("160x90")
    turns.configure(background="#060ce9")
    turns.attributes("-topmost", True)

    # Making the current turn global for the whole in-file program's use
    global turn, visual_turn
    turn = tk.IntVar(value=team_turn) # IntVar semi-auto increments

    visual_turn = tk.StringVar(value=f"Team {turn.get() % len(teams) + 1}")
    visual_turn_label = tk.Label(
        turns,
        textvariable=visual_turn,
        background="#060ce9",
        font=("Bahnschrift SemiBold Condensed", 35),
        fg="#D9D9D9",
    )
    
    visual_turn_label.pack(anchor='center')


def check_done() -> None:
    if all(button.cget("state") == tk.DISABLED for button in buttons.values()):
        done = tk.Toplevel(root)
        done.title("DONE!")
        done.configure(background="#242432")
        done.state("zoomed")

        done_text = tk.Label(
            done,
            bg='#060ce9',
            fg="#E1B530",
            text='All Done!'
        )
        done_text.pack()

        root.after(5000, root.destroy)
        return
    else:
        root.after(100, check_done)


def run():
    root.after(100, check_done)
    root.mainloop()


root = tk.Tk()
score = 0
# Setting the main window properties

root.title("Jeopardy! in Python")
root.configure(background="#060ce9")
root.state("zoomed")

# Adding and configuring the header row

root.rowconfigure(0, weight=1, minsize=100)  # Minsize set to avoid squishing

for i in range(6):
    # Stretch the grid into proportion by ensuring all extra column space is allocated to the widgets
    root.columnconfigure(i, weight=1)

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
for row in range(1, 6):  # Starting on row 1! (0, 1, 2...)
    # Stretch the grid into proportion by ensuring all extra column space is allocated to the widgets
    root.rowconfigure(row, weight=1)
    for column in range(6):
        button = tk.Button(
            root,
            command=lambda r=row, c=column: open_question(r, c),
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

