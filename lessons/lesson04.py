"""Lesson 4: User Input — making programs interactive."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson04(Lesson):
    number = 4
    title = "User Input"
    tagline = "Programs become powerful when they can respond to whoever is running them."
    objectives = [
        "Use input() to ask the user questions",
        "Convert input to numbers with int() and float()",
        "Build a simple interactive program",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Personal Greeter",
            description=(
                "Ask the user for their name, then greet them.\n\n"
                "Example run:\n"
                "  What's your name? Alex\n"
                "  Hello, Alex! Great to meet you!"
            ),
            hint="Use: name = input(\"What's your name? \")\nthen print(f\"Hello, {name}! Great to meet you!\")",
            solution='name = input("What\'s your name? ")\nprint(f"Hello, {name}! Great to meet you!")',
            mock_inputs=["Alex"],
            check_output_contains=["hello", "alex"],
        ),
        Exercise(
            number=2,
            title="Age Calculator",
            description=(
                "Ask for the user's birth year, then calculate and print their age.\n"
                "Use `2026` as the current year.\n\n"
                "Example run:\n"
                "  What year were you born? 2013\n"
                "  You are 13 years old!"
            ),
            hint="Use int(input(...)) to get a number. Then: age = 2026 - birth_year",
            solution=(
                'birth_year = int(input("What year were you born? "))\n'
                'age = 2026 - birth_year\n'
                'print(f"You are {age} years old!")'
            ),
            mock_inputs=["2013"],
            check_output_contains=["13"],
        ),
        Exercise(
            number=3,
            title="Rectangle Area",
            description=(
                "Ask for the `width` and `height` of a rectangle, then print the area.\n\n"
                "Example run:\n"
                "  Width: 8\n"
                "  Height: 5\n"
                "  The area is 40.0"
            ),
            hint="Use float(input(...)) for both. Then area = width * height.",
            solution=(
                'width = float(input("Width: "))\n'
                'height = float(input("Height: "))\n'
                'area = width * height\n'
                'print(f"The area is {area}")'
            ),
            mock_inputs=["8", "5"],
            check_output_contains=["40"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch's \"ask\" Block vs Python's input()"),
            text("In Scratch, you drag an \"ask and wait\" block. Python uses `input()`:"),
            comparison(
                scratch=[
                    "ask [What is your name?] and wait",
                    "say (answer)",
                ],
                python_code=(
                    'name = input("What is your name? ")\n'
                    'print(name)'
                ),
                category="sensing",
            ),
            heading("The Important Catch: input() Always Returns Text"),
            text(
                "Even if the user types `42`, Python sees it as the text `\"42\"`, not the number `42`. "
                "You have to convert it if you want to do math:"
            ),
            code_example(
                '# THIS WON\'T WORK as expected:\n'
                'age = input("How old are you? ")\n'
                'print(age + 1)     # ERROR: can\'t add text + number\n'
                '\n'
                '# THIS WORKS:\n'
                'age = int(input("How old are you? "))\n'
                'print(age + 1)     # Now it\'s a real number'
            ),
            heading("Converting Input Types"),
            code_example(
                'int(input("Enter a whole number: "))    # → integer\n'
                'float(input("Enter a decimal: "))       # → decimal\n'
                'input("Enter anything: ")               # → text (string)'
            ),
            heading("Full Example"),
            code_example(
                'name = input("What\'s your name? ")\n'
                'year = int(input("What year were you born? "))\n'
                'age = 2026 - year\n'
                'print(f"Hi {name}! You\'re {age} years old.")',
                output="What's your name? Alex\nWhat year were you born? 2013\nHi Alex! You're 13 years old.",
            ),
        ]
