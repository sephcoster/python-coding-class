"""Lesson 5: Conditionals — making decisions with if/elif/else."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson05(Lesson):
    number = 5
    title = "Conditionals"
    tagline = "Programs need to make decisions. if/elif/else lets your code choose what to do."
    objectives = [
        "Use if, elif, and else to branch your code",
        "Compare values with ==, !=, <, >, <=, >=",
        "Combine conditions with and / or",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Positive, Negative, or Zero?",
            description=(
                "Set a variable `number` to any value you like.\n"
                "Print whether it's `positive`, `negative`, or `zero`.\n\n"
                "Example (with number = -5):\n"
                "  -5 is negative"
            ),
            starter_code="number = -5",
            hint="Use if number > 0, elif number < 0, else. Use an f-string for the output.",
            solution=(
                'number = -5\n'
                'if number > 0:\n'
                '    print(f"{number} is positive")\n'
                'elif number < 0:\n'
                '    print(f"{number} is negative")\n'
                'else:\n'
                '    print(f"{number} is zero")'
            ),
            check_code_contains=["if", "elif", "else"],
        ),
        Exercise(
            number=2,
            title="Grade Checker",
            description=(
                "Set a variable `score` to a number between 0 and 100.\n"
                "Print the letter grade:\n\n"
                "  90-100 → A\n"
                "  80-89  → B\n"
                "  70-79  → C\n"
                "  60-69  → D\n"
                "  below 60 → F\n\n"
                "Example (score = 85):\n"
                "  Score: 85 → Grade: B"
            ),
            hint="Use if/elif/elif/elif/else. Start with if score >= 90.",
            solution=(
                'score = 85\n'
                'if score >= 90:\n'
                '    grade = "A"\n'
                'elif score >= 80:\n'
                '    grade = "B"\n'
                'elif score >= 70:\n'
                '    grade = "C"\n'
                'elif score >= 60:\n'
                '    grade = "D"\n'
                'else:\n'
                '    grade = "F"\n'
                'print(f"Score: {score} → Grade: {grade}")'
            ),
            check_code_contains=["if", "elif"],
            check_output_contains=["grade"],
        ),
        Exercise(
            number=3,
            title="Password Check",
            description=(
                "Set a variable `password` and a variable `secret`.\n"
                "If they match, print `Access granted!`.\n"
                "If not, print `Access denied!`.\n\n"
                "Try it where they match and where they don't."
            ),
            hint='Use if password == secret: to compare strings.',
            solution=(
                'secret = "python123"\n'
                'password = "python123"\n'
                'if password == secret:\n'
                '    print("Access granted!")\n'
                'else:\n'
                '    print("Access denied!")'
            ),
            check_code_contains=["if", "=="],
            check_output_contains=["access"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch's if/else Block vs Python"),
            comparison(
                scratch=[
                    "if <(score) > (90)> then",
                    "    say [Great job!]",
                    "else",
                    "    say [Keep trying!]",
                    "end",
                ],
                python_code=(
                    'if score > 90:\n'
                    '    print("Great job!")\n'
                    'else:\n'
                    '    print("Keep trying!")'
                ),
                category="control",
            ),
            callout(
                "Python uses a `:` at the end of the `if`/`else` line, "
                "and indentation (spaces) to show what's inside the block. "
                "**Indentation is not optional in Python — it's part of the syntax!**",
                level="warning",
            ),
            heading("Comparison Operators"),
            code_example(
                'x == y    # equal to          (note: TWO equals signs!)\n'
                'x != y    # not equal to\n'
                'x > y     # greater than\n'
                'x < y     # less than\n'
                'x >= y    # greater than or equal to\n'
                'x <= y    # less than or equal to'
            ),
            callout(
                "Common mistake: `=` assigns a value, `==` compares two values.",
                level="warning",
            ),
            heading("elif — Multiple Choices"),
            text("Use `elif` (\"else if\") to check multiple conditions in order:"),
            code_example(
                'temperature = 72\n'
                '\n'
                'if temperature > 90:\n'
                '    print("Hot day!")\n'
                'elif temperature > 70:\n'
                '    print("Nice day!")\n'
                'elif temperature > 50:\n'
                '    print("A bit chilly")\n'
                'else:\n'
                '    print("Bundle up!")',
                output="Nice day!",
            ),
            heading("Combining Conditions"),
            code_example(
                '# and: both must be true\n'
                'if age >= 13 and age <= 17:\n'
                '    print("You\'re a teenager!")\n'
                '\n'
                '# or: at least one must be true\n'
                'if day == "Saturday" or day == "Sunday":\n'
                '    print("Weekend!")\n'
                '\n'
                '# not: flips true/false\n'
                'if not game_over:\n'
                '    print("Keep playing!")'
            ),
        ]
