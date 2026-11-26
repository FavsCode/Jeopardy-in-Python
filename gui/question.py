'''question.py - The question-based logic of the app, like the score and question content.'''


def open_question(row: int | None = None, column: int | None = None) -> None | int:
    """A function to open questions after button clicks and increment the score accordingly."""
    question = tk.Toplevel(root)
    if not row and not column:
        return question.winfo_exists
    
    def exit_question():
        question.destroy()
        turn.set(turn.get()+1)
        visual_turn.set(f"Team {turn.get() % len(teamm) + 1}")

    global score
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
