'''question.py - The question-based logic of Jeopardy! in Python, like the score and question content.'''
import tkinter as tk


def open_question(
        root, 
        teams: list[int],
        team_turn: int,
        scores:dict[str, tk.IntVar],
        buttons: dict[tuple[int, int], tk.Button],
        row: int, 
        column: int,
        questions: dict[tuple[int, int], tuple[str, str]],
        on_close
):
    """A function to open questions after button clicks and increment the score accordingly."""
    question = tk.Toplevel(root)

    def exit_question() -> None:
        # Increment the score
        additional_score = int(buttons[(row, column)].cget("text").strip("$")) # The value of the button
        scores[f'Team {team_turn % len(teams) + 1}'].set(scores[f'Team {team_turn % len(teams) + 1}'].get() + additional_score)
        
        # Close the question
        question.destroy()
        on_close()

    
    # Disable the button after use
    buttons[(row, column)].config(state=tk.DISABLED)
    
    question.protocol("WM_DELETE_WINDOW", exit_question) # Closing the window with the X still changes the current team

    question.title("QUESTION")
    question.configure(background="#060ce9")
    question.state("zoomed")

    label = tk.Label(
                question,
                background="#060ce9",
                font=("Georgia Bold", 35),
                fg="#D9D9D9",
                text=questions[(1, 1)][0],
            )
    label.pack(side="top")
    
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
    return exit_question