# Jeopardy! in Python

*Jeopardy!* in Python is exactly what it sounds like. The popular American game show, *Jeopardy!*, made for custom-playthroughs in Python! This project is targeted mostly towards classroom settings, but it can also be used in casual, work, and family environments for a shot at the game of *Jeopardy!* without all of the extra knowledge.

**V1.0.0.**

## Tech Stack

- **Language:** Python
- **GUI Framework:** Tkinter
- **Testing:** pytest
- **Version Control:** Git, GitHub

## Functionality

A fairly accurate copy of *Jeopardy!* adapted for a classroom setting with teams, scores, leaderboards, winner calculating, and interactivity.

**With...**

- Automatic score incrementation
- Customizable team counts
- Automatic winner selection and congratulations
- Question timers
- Custom categories and questions

**And possibly...**

- An automatically generated answer sheet (for program use)
- Up to 6 teams in play
- Team naming
- *Final Jeopardy!*

## Usage

Please use your device's terminal to run the application

### Make sure you have Git and Python installed to run the program

Install Git at: <https://git-scm.com/install>
Install Python at: <https://www.python.org/downloads>

#### 1. Clone/Download the repository

  ```bash
  git clone https://github.com/FavsCode/Jeopardy-in-Python.git
  cd Jeopardy-in-Python
  ```

#### 2. Create and activate a virtual environment (optional, but recommended)

  ```bash
  python -m venv .venv
  ```
  
##### Windows (Command Prompt)

  ```bash
  .venv\Scripts\activate.bat
  ```

##### Windows (PowerShell)

  ```bash
  .\.venv\Scripts\Activate.ps1
  ```

##### Linux/macOS

  ```bash
  source .venv/bin/activate
  ```

#### 3. Install the required dependencies

  ```bash
  pip install -r requirements.txt
  ```

#### 4. Run the program

  ```bash
  python main.py
  ```

**Usage Tip:** You can resize the floating windows and drag them around!

## Usage Troubleshooting

  1. *If steps 2 or 4 aren't working, try replacing the word 'python' with 'py'*
  2. *If PowerShell isn't allowing you to run the commands, try running the following:*

```bash
      .\.venv\Scripts\python.exe -m pip install -r requirements.txt
      .\.venv\Scripts\python.exe main.py
  ```

## Project Structure

```bash
Jeopardy!/
│
├── docs/
│   └── PLAN.md          # Project definition and checklist
│
├── gui/  
│   ├── __init__.py      # Initializes gui/ as a module
│   ├── app.py           # The main visual generation
│   ├── question.py      # The visual question presentation and logic
│   └── scoreboard.py    # The scoreboard logic
│
├── tests/  
│   ├── conftest.py      # Pytest fixture helper functions
│   ├── test_app.py      # Tests for the technical functionality of app.py
│   ├── test_memory.py   # Tests for the technical functionality of memory.py
│   └── test_question.py # Tests for the technical functionality of question.py
│
├── .gitignore           # Ignoring cache or extra files in the push
├── main.py              # The main entry point of the program   
├── memory.py            # The CSV based board saving logic (mainly q & a)  
├── README.md            # The project description and overview
└── requirements.txt     # The project installation requirements to run

```
