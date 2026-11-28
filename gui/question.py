'''question.py - The question-based logic of Jeopardy! in Python, like the score and question content.'''
import tkinter as tk


def open_question(
        root, 
        teams: list[int] | None = None,
        buttons: dict[tuple[int, int], tk.Button] | None = None,
        row: int | None = None, 
        column: int | None = None, 
        turn: tk.IntVar | None = None, 
        visual_turn: tk.StringVar | None = None
) -> None | int:
    """A function to open questions after button clicks and increment the score accordingly."""
    question = tk.Toplevel(root)

    if not row and not column: # If next to nothing was passed, the check is if the window itself exists.
        return question.winfo_exists()

    # Avoiding warmings
    if row != None and column != None and turn != None and visual_turn != None and teams != None and buttons != None:
        def exit_question():
            question.destroy()
            turn.set(turn.get()+1)
            visual_turn.set(f"Team {turn.get() % len(teams) + 1}")

            score = 0
            # Disable the button after use
            buttons[(row, column)].config(state=tk.DISABLED)
            score += int(buttons[(row, column)].cget("text").strip("$"))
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
    else:
        raise TypeError("open_question() missing arguments.")