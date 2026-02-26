# 🐍 Python Coding Class

A self-paced, browser-based Python course for kids who already know Scratch. Each lesson compares Scratch blocks to Python code side-by-side, so the concepts feel familiar right away.

## Features

- **10 lessons** from variables to a working mini-game
- **Scratch → Python comparisons** with color-coded blocks for each concept category
- **In-browser code editor** with syntax highlighting and instant feedback
- **Multiple student profiles** — each student gets their own progress, stored locally
- **No internet required** after setup — runs entirely on your computer

## Lessons

| # | Topic | What you'll build |
|---|-------|-------------------|
| 1 | Variables | Store and change values |
| 2 | Printing & Output | Talk to the screen with `print()` |
| 3 | Math & Operators | Calculations, powers, remainders |
| 4 | User Input | Interactive programs with `input()` |
| 5 | Conditionals | `if` / `elif` / `else` decisions |
| 6 | For Loops | Repeat with `range()` and lists |
| 7 | While Loops | Repeat until something changes |
| 8 | Lists | Playlists, scoreboards, inventories |
| 9 | Functions | Write once, use everywhere |
| 10 | Mini Project | Build a number guessing game |

## Setup

**Requirements:** Python 3.10 or newer ([download](https://www.python.org/downloads/))

```bash
git clone https://github.com/sephcoster/python-coding-class.git
cd python-coding-class
bash setup.sh
```

`setup.sh` checks your Python version, creates a virtual environment, and installs Flask. It will offer to launch the app when it's done.

## Running

```bash
./run.sh
```

Opens your browser at `http://localhost:5000`. Press `Ctrl+C` in the terminal to stop the server.

## How it works

- **Backend:** Flask serves lesson content and runs student code safely in a sandbox
- **Progress:** Stored in a local SQLite database (`.coding_class.db`) — never sent anywhere
- **Multiple students:** Each student gets their own profile; switch between them from the header
- **Reset:** The ↺ button in the header resets the current student's progress without affecting others

## Project structure

```
python-coding-class/
├── lessons/          # Lesson content and exercises (one file per lesson)
├── utils/
│   ├── runner.py     # Safe sandboxed code execution
│   └── db.py         # SQLite progress tracking
├── static/           # Frontend (HTML, CSS, JS — no frameworks)
├── server.py         # Flask API
├── setup.sh          # One-time setup script
└── run.sh            # Launch script
```

## For parents / teachers

- All code runs locally — nothing is sent to the internet
- The Reset button (↺) clears lesson completions for the current student only
- To add a new student, click the student name in the top-right corner
- Student progress is saved in `.coding_class.db` in the project folder — back this up if you want to preserve it
