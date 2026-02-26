"""Lesson 10: Mini Project — Number Guessing Game."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson10(Lesson):
    number = 10
    title = "Mini Project: Guessing Game"
    tagline = "Time to put everything together and build a real game!"
    objectives = [
        "Combine variables, input, conditionals, and loops",
        "Use the random module",
        "Build a complete, playable program",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Step 1: Import random and pick a number",
            description=(
                "Write code that:\n"
                "1. Imports the `random` module\n"
                "2. Picks a random number between 1 and 100 using `random.randint()`\n"
                "3. Prints it (so you can check it works)\n\n"
                "(In the real game we won't print the secret — but for testing, we will!)"
            ),
            hint="import random\nsecret = random.randint(1, 100)\nprint(secret)",
            solution="import random\nsecret = random.randint(1, 100)\nprint(secret)",
            check_code_contains=["import random", "randint"],
            run_only=True,
        ),
        Exercise(
            number=2,
            title="Step 2: Get a guess from the player",
            description=(
                "Add code that asks the player for a guess using `input()` "
                "and converts it to an integer. Print what they guessed.\n\n"
                "Example:\n"
                "  Your guess: 50\n"
                "  You guessed 50"
            ),
            hint='guess = int(input("Your guess: "))\nprint(f"You guessed {guess}")',
            solution='guess = int(input("Your guess: "))\nprint(f"You guessed {guess}")',
            check_code_contains=["input", "int"],
            mock_inputs=["50"],
            check_output_contains=["50"],
        ),
        Exercise(
            number=3,
            title="Step 3: Compare guess to secret",
            description=(
                "Set `secret = 42` and `guess = 50` manually.\n"
                "Write an `if`/`elif`/`else` that prints:\n"
                "  `Too high!` if guess > secret\n"
                "  `Too low!` if guess < secret\n"
                "  `Correct!` if equal\n\n"
                "Expected output: Too high!"
            ),
            hint='if guess > secret:\n    print("Too high!")\nelif guess < secret:\n    print("Too low!")\nelse:\n    print("Correct!")',
            solution=(
                'secret = 42\n'
                'guess = 50\n'
                'if guess > secret:\n'
                '    print("Too high!")\n'
                'elif guess < secret:\n'
                '    print("Too low!")\n'
                'else:\n'
                '    print("Correct!")'
            ),
            check_code_contains=["if", "elif", "else"],
            check_output_contains=["Too high"],
        ),
        Exercise(
            number=4,
            title="Build the Full Game!",
            description=(
                "Combine everything into a complete guessing game:\n"
                "  - Use `import random` and `random.randint(1, 100)`\n"
                "  - Use a `while True` loop\n"
                "  - Use `break` when the player guesses correctly\n"
                "  - Count their guesses and tell them at the end\n\n"
                "**Bonus challenges:**\n"
                "  - Tell them if they're getting warmer or colder\n"
                "  - Let them choose difficulty (easy: 1–20, hard: 1–1000)\n"
                "  - Let them play again after winning\n"
                "  - Track their best score (fewest guesses)"
            ),
            hint="Start with: import random\nthen def play_game(): with a while True: loop inside.",
            solution=(
                'import random\n'
                '\n'
                'def play_game():\n'
                '    secret = random.randint(1, 100)\n'
                '    guesses = 0\n'
                '    print("I\'m thinking of a number between 1 and 100!")\n'
                '\n'
                '    while True:\n'
                '        guess = int(input("Your guess: "))\n'
                '        guesses += 1\n'
                '\n'
                '        if guess < secret:\n'
                '            print("Too low! Try higher.")\n'
                '        elif guess > secret:\n'
                '            print("Too high! Try lower.")\n'
                '        else:\n'
                '            print(f"Correct! You got it in {guesses} guesses!")\n'
                '            break\n'
                '\n'
                'play_game()'
            ),
            mock_inputs=["50", "75", "60", "55", "42"],
            run_only=True,
        ),
    ]

    def sections(self) -> list:
        return [
            heading("The Game Plan"),
            text(
                "We're building a **Number Guessing Game**:\n\n"
                "1. The computer picks a random number between 1 and 100\n"
                "2. The player tries to guess it\n"
                "3. After each guess, the game says `too high`, `too low`, or `correct!`\n"
                "4. The game counts how many guesses it took"
            ),
            heading("New Tool: the random Module"),
            text("Python comes with a huge library of tools. One is `random`:"),
            code_example(
                "import random\n"
                "\n"
                "number = random.randint(1, 100)  # random integer 1 to 100\n"
                "print(number)                    # different every time!"
            ),
            heading("The Complete Game"),
            code_example(
                "import random\n"
                "\n"
                "def play_game():\n"
                "    secret = random.randint(1, 100)\n"
                "    guesses = 0\n"
                "    print(\"I'm thinking of a number between 1 and 100!\")\n"
                "\n"
                "    while True:\n"
                "        guess = int(input(\"Your guess: \"))\n"
                "        guesses += 1\n"
                "\n"
                "        if guess < secret:\n"
                "            print(\"Too low! Try higher.\")\n"
                "        elif guess > secret:\n"
                "            print(\"Too high! Try lower.\")\n"
                "        else:\n"
                "            print(f\"Correct! You got it in {guesses} guesses!\")\n"
                "            break\n"
                "\n"
                "play_game()",
                label="Complete game",
            ),
            callout(
                "Now you'll build this step by step in the exercises below. "
                "Each exercise adds one piece of the puzzle!",
                level="tip",
            ),
        ]
