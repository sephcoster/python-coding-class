"""Lesson 6: For Loops — repeating a fixed number of times."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson06(Lesson):
    number = 6
    title = "For Loops"
    tagline = "Loops let you repeat code without copy-pasting it over and over."
    objectives = [
        "Use for loops with range() to repeat code",
        "Use the loop variable inside the loop",
        "Loop over a list of items",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Count to Ten",
            description=(
                "Print the numbers `1` through `10`, each on its own line.\n\n"
                "Expected output:\n"
                "  1\n"
                "  2\n"
                "  ...\n"
                "  10"
            ),
            hint="Use: for i in range(1, 11):  then print(i)",
            solution="for i in range(1, 11):\n    print(i)",
            check_code_contains=["for", "range"],
            check_output_contains=["1", "10"],
        ),
        Exercise(
            number=2,
            title="Multiplication Table",
            description=(
                "Print the 7 times table from 1×7 to 10×7.\n\n"
                "Expected output:\n"
                "  1 x 7 = 7\n"
                "  2 x 7 = 14\n"
                "  ...\n"
                "  10 x 7 = 70"
            ),
            hint='for i in range(1, 11):  then print(f"{i} x 7 = {i * 7}")',
            solution='for i in range(1, 11):\n    print(f"{i} x 7 = {i * 7}")',
            check_code_contains=["for", "range"],
            check_output_contains=["7 = 7", "70"],
        ),
        Exercise(
            number=3,
            title="Favorite Things",
            description=(
                "Create a list of at least 4 things you like.\n"
                "Use a `for` loop to print each one with a number.\n\n"
                "Example:\n"
                "  1. Gaming\n"
                "  2. Pizza\n"
                "  3. Music\n"
                "  4. Coding"
            ),
            hint='favorites = ["Gaming", "Pizza", "Music"]\nfor i, item in enumerate(favorites, 1):\n    print(f"{i}. {item}")',
            solution=(
                'favorites = ["Gaming", "Pizza", "Music", "Coding"]\n'
                'for i, item in enumerate(favorites, 1):\n'
                '    print(f"{i}. {item}")'
            ),
            check_code_contains=["for"],
            run_only=True,
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch's \"Repeat\" Block vs Python's for Loop"),
            comparison(
                scratch=[
                    "repeat (10)",
                    "    say [Hello!]",
                    "end",
                ],
                python_code=(
                    "for i in range(10):\n"
                    '    print("Hello!")'
                ),
                category="control",
            ),
            text(
                "The `i` is a variable that changes each loop — it counts "
                "from 0 up to (but not including) the number you give `range()`."
            ),
            heading("range() — Controlling the Count"),
            code_example(
                "range(5)         # 0, 1, 2, 3, 4\n"
                "range(1, 6)      # 1, 2, 3, 4, 5\n"
                "range(0, 10, 2)  # 0, 2, 4, 6, 8  (step by 2)\n"
                "range(10, 0, -1) # 10, 9, 8, ..., 1  (count down!)"
            ),
            heading("Using the Loop Variable"),
            code_example(
                "for i in range(1, 6):\n"
                '    print(f"{i} squared is {i ** 2}")',
                output="1 squared is 1\n2 squared is 4\n3 squared is 9\n4 squared is 16\n5 squared is 25",
            ),
            heading("Looping Over a List"),
            text("You can loop over any list of items directly:"),
            code_example(
                'fruits = ["apple", "banana", "cherry"]\n'
                "for fruit in fruits:\n"
                '    print(f"I like {fruit}!")',
                output="I like apple!\nI like banana!\nI like cherry!",
            ),
            heading("enumerate() — Loop With a Counter"),
            code_example(
                'colors = ["red", "green", "blue"]\n'
                "for i, color in enumerate(colors, 1):\n"
                '    print(f"{i}. {color}")',
                output="1. red\n2. green\n3. blue",
            ),
        ]
