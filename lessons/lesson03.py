"""Lesson 3: Math & Operators — making Python do calculations."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson03(Lesson):
    number = 3
    title = "Math & Operators"
    tagline = "Python is a powerful calculator — and you can use math everywhere in your programs."
    objectives = [
        "Use +, -, *, / and ** for calculations",
        "Understand integer vs float division",
        "Use math inside print() and variables",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Seconds in a Day",
            description=(
                "Calculate how many seconds are in a day and print the result.\n\n"
                "Hint: 60 seconds × 60 minutes × 24 hours\n\n"
                "Expected output:\n"
                "  86400"
            ),
            hint="Try: print(60 * 60 * 24)",
            solution="print(60 * 60 * 24)",
            check_output_contains=["86400"],
        ),
        Exercise(
            number=2,
            title="Power Up",
            description=(
                "Calculate 2 to the power of 10 (that's 2 × 2 × 2 × ... ten times).\n"
                "Store it in a variable called `result` and print it with a label:\n\n"
                "  2 to the power of 10 is 1024"
            ),
            hint="Use ** for powers: 2 ** 10. Then use an f-string to print the label.",
            solution='result = 2 ** 10\nprint(f"2 to the power of 10 is {result}")',
            check_output_contains=["1024"],
        ),
        Exercise(
            number=3,
            title="Split the Bill",
            description=(
                "You and 3 friends split a $47.80 pizza bill equally.\n"
                "Calculate each person's share and print it.\n\n"
                "Expected output (rounded to 2 decimal places):\n"
                "  Each person pays: $11.95"
            ),
            hint='Try: share = 47.80 / 4  then print(f"Each person pays: ${share:.2f}")',
            solution='bill = 47.80\nshare = bill / 4\nprint(f"Each person pays: ${share:.2f}")',
            check_output_contains=["11.95"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch Operators vs Python"),
            text("Scratch has operator blocks for math. Python uses symbols:"),
            comparison(
                scratch=[
                    "( 10 ) + ( 5 )   → 15",
                    "( 10 ) - ( 5 )   → 5",
                    "( 10 ) * ( 5 )   → 50",
                    "( 10 ) / ( 5 )   → 2",
                ],
                python_code=(
                    "10 + 5    # → 15\n"
                    "10 - 5    # → 5\n"
                    "10 * 5    # → 50\n"
                    "10 / 5    # → 2.0"
                ),
                category="operators",
            ),
            heading("Extra Operators Python Has"),
            code_example(
                '2 ** 8      # power:        256\n'
                '17 // 5     # floor divide: 3  (no remainder)\n'
                '17 % 5      # remainder:    2  (called "modulo")'
            ),
            callout(
                "**Modulo (%)** is surprisingly useful — it tells you the remainder. "
                "Classic use: `number % 2 == 0` checks if a number is even.",
                level="tip",
            ),
            heading("Integer vs Float"),
            code_example(
                "10 / 3      # → 3.3333...  (always gives a decimal)\n"
                "10 // 3     # → 3          (chops off the decimal)\n"
                "10 % 3      # → 1          (what's left over)"
            ),
            heading("Math in f-Strings"),
            text("You can format numbers inside f-strings:"),
            code_example(
                'price = 9.5\n'
                'print(f"Price: ${price:.2f}")       # → Price: $9.50\n'
                'print(f"Pi is about {3.14159:.3f}") # → Pi is about 3.142',
                output="Price: $9.50\nPi is about 3.142",
            ),
            text("The `:.2f` means \"format as a float with 2 decimal places\"."),
            heading("Order of Operations"),
            text("Python follows standard math order (PEMDAS / BODMAS):"),
            code_example(
                "2 + 3 * 4      # → 14  (multiply first)\n"
                "(2 + 3) * 4    # → 20  (brackets first)"
            ),
        ]
