"""Lesson 9: Functions — reusable blocks of code."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson09(Lesson):
    number = 9
    title = "Functions"
    tagline = "Functions let you name a block of code and run it whenever you need it — like creating your own Scratch blocks."
    objectives = [
        "Define functions with def",
        "Pass information into functions using parameters",
        "Return values from functions using return",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Greeting Function",
            description=(
                "Write a function called `greet` that takes a `name` "
                "and prints a greeting.\n\n"
                "Then call it three times with different names.\n\n"
                "Example:\n"
                "  Hello, Alex!\n"
                "  Hello, Jordan!\n"
                "  Hello, Sam!"
            ),
            hint='def greet(name):\n    print(f"Hello, {name}!")\n\ngreet("Alex")',
            solution=(
                'def greet(name):\n'
                '    print(f"Hello, {name}!")\n'
                '\n'
                'greet("Alex")\n'
                'greet("Jordan")\n'
                'greet("Sam")'
            ),
            check_code_contains=["def", "greet"],
            check_output_contains=["Hello"],
        ),
        Exercise(
            number=2,
            title="Double It",
            description=(
                "Write a function called `double` that takes a number "
                "and **returns** twice that number.\n\n"
                "Then print the results of calling it with 5, 12, and 100.\n\n"
                "Expected output:\n"
                "  10\n"
                "  24\n"
                "  200"
            ),
            hint="def double(n):\n    return n * 2\n\nprint(double(5))",
            solution=(
                'def double(n):\n'
                '    return n * 2\n'
                '\n'
                'print(double(5))\n'
                'print(double(12))\n'
                'print(double(100))'
            ),
            check_code_contains=["def", "return"],
            check_output_contains=["10", "24", "200"],
        ),
        Exercise(
            number=3,
            title="Is It Even?",
            description=(
                "Write a function called `is_even` that takes a number "
                "and returns `True` if it's even, `False` if it's odd.\n\n"
                "Then test it:\n\n"
                "Expected output:\n"
                "  True\n"
                "  False\n"
                "  True"
            ),
            hint="Use the modulo operator: return number % 2 == 0",
            solution=(
                'def is_even(number):\n'
                '    return number % 2 == 0\n'
                '\n'
                'print(is_even(4))\n'
                'print(is_even(7))\n'
                'print(is_even(100))'
            ),
            check_code_contains=["def", "return"],
            check_output_contains=["True", "False"],
        ),
        Exercise(
            number=4,
            title="Temperature Converter",
            description=(
                "Write a function called `celsius_to_fahrenheit` "
                "that converts a Celsius temperature to Fahrenheit.\n\n"
                "Formula: F = (C × 9/5) + 32\n\n"
                "Test it with 0, 100, and 37:\n\n"
                "Expected output:\n"
                "  0°C = 32.0°F\n"
                "  100°C = 212.0°F\n"
                "  37°C = 98.6°F"
            ),
            hint='def celsius_to_fahrenheit(c):\n    return (c * 9/5) + 32\n\nprint(f"0°C = {celsius_to_fahrenheit(0)}°F")',
            solution=(
                'def celsius_to_fahrenheit(c):\n'
                '    return (c * 9/5) + 32\n'
                '\n'
                'for temp in [0, 100, 37]:\n'
                '    f = celsius_to_fahrenheit(temp)\n'
                '    print(f"{temp}°C = {f}°F")'
            ),
            check_code_contains=["def", "return"],
            check_output_contains=["32", "212"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch \"My Blocks\" vs Python Functions"),
            comparison(
                scratch=[
                    "define greet (name)",
                    "    say [Hello, ] + (name)",
                    "",
                    "greet [Alex]",
                ],
                python_code=(
                    'def greet(name):\n'
                    '    print(f"Hello, {name}!")\n'
                    '\n'
                    'greet("Alex")'
                ),
                category="myblocks",
            ),
            heading("Anatomy of a Function"),
            code_example(
                'def add(a, b):        # def, name, parameters\n'
                '    result = a + b    # function body (indented)\n'
                '    return result     # send a value back\n'
                '\n'
                'total = add(3, 4)     # call it, store the result\n'
                'print(total)          # 7',
                output="7",
            ),
            callout(
                "**Key terms:**\n"
                "`def` — keyword to start a function definition\n"
                "`parameters` — variables that receive values when called\n"
                "`return` — sends a result back to whoever called the function\n"
                "`call` — running the function with specific values",
                level="info",
            ),
            heading("Functions Without return"),
            text("Some functions just DO something — no return needed:"),
            code_example(
                'def print_banner(text):\n'
                '    print("=" * 30)\n'
                '    print(text)\n'
                '    print("=" * 30)\n'
                '\n'
                'print_banner("GAME OVER")',
                output="==============================\nGAME OVER\n==============================",
            ),
            heading("Default Parameter Values"),
            code_example(
                'def greet(name, greeting="Hello"):\n'
                '    print(f"{greeting}, {name}!")\n'
                '\n'
                'greet("Alex")               # Hello, Alex!\n'
                'greet("Sam", "Hey there")   # Hey there, Sam!',
                output="Hello, Alex!\nHey there, Sam!",
            ),
            heading("Why Functions?"),
            callout(
                "**Write once, use many times.** Instead of copy-pasting the same code, "
                "write a function and call it whenever you need it.\n\n"
                "**Easier to fix bugs.** Fix the function once and it's fixed everywhere.\n\n"
                "**Clearer code.** `greet(\"Alex\")` is much easier to read than 5 lines doing the same thing.",
                level="tip",
            ),
        ]
