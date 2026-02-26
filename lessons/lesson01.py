"""Lesson 1: Variables — storing information."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson01(Lesson):
    number = 1
    title = "Variables"
    tagline = "Variables are like labeled boxes — you put a value in, give it a name, and use it later."
    objectives = [
        "Create variables to store text, numbers, and True/False values",
        "Use variables in your code",
        "Understand how Python variables differ from Scratch",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Your First Variable",
            description=(
                "Create a variable called `name` and store your name in it.\n"
                "Then create a variable called `age` and store your age.\n"
                "Finally, `print` both variables.\n\n"
                "Example output (with your own name/age):\n"
                "  Alex\n"
                "  13"
            ),
            hint="Use name = \"YourName\" and age = 13, then print(name) and print(age).",
            solution='name = "Alex"\nage = 13\nprint(name)\nprint(age)',
            check_output_contains=["13"],
        ),
        Exercise(
            number=2,
            title="Swap It Out",
            description=(
                "Variables can be **changed** after you set them — that's the whole point!\n\n"
                "Start with `score = 0`, print it.\n"
                "Then change `score` to `100`, and print it again.\n\n"
                "Expected output:\n"
                "  0\n"
                "  100"
            ),
            hint="Set score = 0, print(score), then score = 100, print(score).",
            solution="score = 0\nprint(score)\nscore = 100\nprint(score)",
            check_output_contains=["0", "100"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Variables in Scratch vs Python"),
            text(
                "In Scratch, you've used variables before. You drag a block like "
                "`set [score] to [0]` to create and store a value. "
                "In Python, it's the same idea — just written differently:"
            ),
            comparison(
                scratch=["set [score ▼] to (0)"],
                python_code="score = 0",
                category="variables",
            ),
            heading("The Three Main Types of Variables"),
            text("**1. Text (called a \"string\")** — wrap it in quotes:"),
            code_example('favorite_game = "Minecraft"\nplayer_name = "Alex"'),
            text("**2. Numbers** — just write the number:"),
            code_example('score = 0\nlevel = 5\nhealth = 100.0   # decimals work too'),
            text("**3. True / False (called a \"boolean\"):**"),
            code_example('is_alive = True\ngame_over = False'),
            heading("Quotes: When to Use Them (and When Not To)"),
            text(
                "This is one of the most common sources of confusion in Python. "
                "The rule is simple: **text needs quotes, everything else doesn't.**"
            ),
            code_example(
                '# Text (strings) — always use quotes\n'
                'name = "Alex"         # ✓ correct\n'
                'name = Alex           # ✗ ERROR — Python thinks Alex is a variable\n'
                '\n'
                '# Numbers — never use quotes\n'
                'age = 13              # ✓ correct\n'
                'age = "13"            # works, but now it\'s text, not a number!\n'
                '\n'
                '# Booleans — never use quotes\n'
                'game_over = True      # ✓ correct\n'
                'game_over = "True"    # works, but this is text, not a real True/False'
            ),
            callout(
                "When you **use** a variable, never put quotes around it.\n"
                "`print(name)` prints what's stored in `name`.\n"
                "`print(\"name\")` prints the literal word name — probably not what you want!",
                level="tip",
            ),
            callout(
                "If you forget quotes around text, Python sees `Alex` and thinks "
                "you mean a variable called `Alex`. Since that variable doesn't exist, "
                "you get: `NameError: name 'Alex' is not defined`.\n"
                "The fix is almost always to add quotes: `\"Alex\"`.",
                level="warning",
            ),
            heading("Naming Rules"),
            callout(
                "✓ Use letters, numbers, and underscores: `player_name`, `level2`\n"
                "✓ No spaces — use underscore instead: `high_score`\n"
                "✗ Don't start with a number: `2fast` won't work\n"
                "✗ Case matters: `Score` and `score` are different variables",
                level="info",
            ),
        ]
