"""main.py - The main entry point of the program."""
def main() -> None:
    """The main entry point of the program.
    
    Raises:
        ValueError: If the inputted team number is invalid
    """
    teams = None

    # 2 teams minimum; 6 teams maximum
    while teams not in range(2, 7):
        try:
            teams = int(input("How many teams would you like to play with? "))
        except ValueError:
            continue

    # Make teams a list and begin at one for convenience.
    teams = [i for i in range(1, teams + 1)] # type: ignore

    # Run the program. 
    from gui.app import run # noqa: I001 Imported late to avoid the window's early opening
    run(teams)


if __name__ == "__main__":
    main()
