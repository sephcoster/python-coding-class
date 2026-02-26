"""Lesson 2: Printing & Output — talking to the screen."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson02(Lesson):
    number = 2
    title = "Printing & Output"
    tagline = "Every program needs a way to show results. In Python, that's print()."
    objectives = [
        "Use print() to display text and numbers",
        "Combine variables and text using f-strings",
        "Print multiple things at once",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Hello, World!",
            description=(
                "Every programmer's first program: print `Hello, world!`\n"
                "(This is a coding tradition that goes back decades!)\n\n"
                "Expected output:\n"
                "  Hello, world!"
            ),
            hint='Use print("Hello, world!")',
            solution='print("Hello, world!")',
            check_output_contains=["Hello, world!"],
        ),
        Exercise(
            number=2,
            title="Introduce Yourself",
            description=(
                "Create variables for your `name` and `age`, then use an "
                "**f-string** to print a sentence like:\n\n"
                "  My name is Alex and I am 13 years old.\n\n"
                "(Use your own name and age!)"
            ),
            hint='Try: print(f"My name is {name} and I am {age} years old.")',
            solution='name = "Alex"\nage = 13\nprint(f"My name is {name} and I am {age} years old.")',
            check_output_contains=["my name is", "years old"],
        ),
        Exercise(
            number=3,
            title="Multi-Line Output",
            description=(
                "Print these three lines using three separate `print()` calls:\n\n"
                "  Line 1\n"
                "  Line 2\n"
                "  Line 3"
            ),
            hint="Call print() three times, once for each line.",
            solution='print("Line 1")\nprint("Line 2")\nprint("Line 3")',
            check_output_contains=["Line 1", "Line 2", "Line 3"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch's \"say\" vs Python's print()"),
            text("In Scratch, you drag the \"say\" block to show a message. In Python, you call `print()`:"),
            comparison(
                scratch=["say [Hello!] for (2) secs"],
                python_code='print("Hello!")',
                category="looks",
            ),
            heading("Printing Variables"),
            text("You can print variables directly, or mix them with text:"),
            code_example(
                'score = 42\n'
                'print(score)            # prints: 42\n'
                'print("Score:", score)  # prints: Score: 42',
                output="42\nScore: 42",
            ),
            heading("f-Strings — The Best Way to Mix Text and Variables"),
            text(
                "Put an `f` before the quote, then use `{ }` to drop variables in:"
            ),
            code_example(
                'name = "Alex"\n'
                'level = 7\n'
                'print(f"Player {name} is on level {level}!")',
                output="Player Alex is on level 7!",
            ),
            text(
                "**Why f-strings?** They're the modern, readable way to build strings. "
                "The `f` stands for \"formatted\"."
            ),
            heading("Other print() Tricks"),
            code_example(
                'print("A", "B", "C")       # prints with spaces: A B C\n'
                'print("A", "B", sep="-")   # custom separator:   A-B\n'
                'print("No newline", end="") # stay on same line'
            ),
        ]
