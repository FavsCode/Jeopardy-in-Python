'''question.py - The question-based logic of Jeopardy! in Python, like the score and question content.'''
import tkinter as tk


def open_question(
        root, 
        buttons: dict[tuple[int, int], tk.Button],
        row: int, 
        column: int,
        on_close
) -> None:
    """A function to open questions after button clicks and increment the score accordingly."""
    question = tk.Toplevel(root)

    def exit_question() -> None:
        question.destroy()
        on_close()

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