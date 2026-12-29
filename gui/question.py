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

    def exit_question_wrong() -> None:
        # Close the question
        question.destroy()
        on_close()

    def exit_question_right() -> None:
            # Increment the score
            additional_score = int(buttons[(row, column)].cget("text").strip("$")) # The value of the button
            scores[f'Team {team_turn % len(teams) + 1}'].set(scores[f'Team {team_turn % len(teams) + 1}'].get() + additional_score)
            
            # Close the question
            question.destroy()
            on_close()
    
    # Disable the button after use
    buttons[(row, column)].config(state=tk.DISABLED)
    
    question.protocol("WM_DELETE_WINDOW", exit_question_wrong) # Closing the window with the X still changes the current team

    question.title("QUESTION")
    question.configure(background="#060ce9")
    question.state("zoomed")

    ask = tk.Label(
                question,
                background="#060ce9",
                font=("Georgia Bold", 35),
                fg="#D9D9D9",
                text=questions[(row, column)][0]
            )
    answer = tk.Label(
                question,
                background="#060ce9",
                font=("Georgia Bold", 35),
                fg="#E1B530",
                text=questions[(row, column)][1]
            )
    ask.pack(side="top")
    answer.pack_forget()

    wrong_button = tk.Button(
        question,
        command=exit_question_wrong,
        background="#FF3131",
        borderwidth=2,
        relief="solid",
        font=("Candara", 35),
        fg="#E1B530",
        text="WRONG/TIMEOUT!"
    )

    right_button = tk.Button(
            question,
            command=exit_question_right,
            background="#39FF14",
            borderwidth=2,
            relief="solid",
            font=("Candara", 35),
            fg="#E1B530",
            text="RIGHT!"
        )
    wrong_button.pack(side="bottom", anchor="e", ipadx=15)
    right_button.pack(side="bottom", anchor="w", ipadx=15,)

    # Answer reveal countdown
    seconds = tk.IntVar(value=10) # The amount of seconds used in online Jeopardy!
    mins, secs = divmod(seconds.get(), 60) 
    time_str = tk.StringVar(value=f"Time Remaining:\n{mins:02d}:{secs:02d}")

    timer = tk.Label(
                question,
                background="#060ce9",
                font=("Georgia Bold", 35),
                fg="#E1B530",
                textvariable=time_str
            )
    timer.pack(side='left')

    def tick():
        remaining = seconds.get()
        time_str.set(f"{remaining // 60:02d}:{remaining % 60:02d}")

        if remaining > 0:
            seconds.set(remaining - 1)
            question.after(1000, tick)
        else:
            answer.pack(padx=(0, 150), side="bottom", anchor='center')

    tick()
    return exit_question_right # For testing, I believe