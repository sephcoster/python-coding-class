"""Lesson 7: While Loops — repeating until a condition changes."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson07(Lesson):
    number = 7
    title = "While Loops"
    tagline = "While loops keep going as long as something is true — perfect when you don't know how many times you'll repeat."
    objectives = [
        "Use while loops to repeat until a condition is False",
        "Avoid infinite loops by updating your condition variable",
        "Use break to exit a loop early",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Countdown!",
            description=(
                "Use a `while` loop to count down from `10` to `1`, "
                "then print `Blastoff!`\n\n"
                "Expected output:\n"
                "  10\n"
                "  9\n"
                "  ...\n"
                "  1\n"
                "  Blastoff!"
            ),
            hint="Start with count = 10. while count >= 1: print(count), count -= 1. Then print Blastoff!",
            solution=(
                'count = 10\n'
                'while count >= 1:\n'
                '    print(count)\n'
                '    count -= 1\n'
                'print("Blastoff!")'
            ),
            check_code_contains=["while"],
            check_output_contains=["10", "1", "Blastoff"],
        ),
        Exercise(
            number=2,
            title="Even Numbers",
            description=(
                "Print all even numbers from `2` to `20` using a `while` loop.\n\n"
                "Expected output:\n"
                "  2\n"
                "  4\n"
                "  ...\n"
                "  20"
            ),
            hint="Start with n = 2. while n <= 20: print(n), n += 2",
            solution=(
                'n = 2\n'
                'while n <= 20:\n'
                '    print(n)\n'
                '    n += 2'
            ),
            check_code_contains=["while"],
            check_output_contains=["2", "20"],
        ),
        Exercise(
            number=3,
            title="Sum Until 100",
            description=(
                "Start with `total = 0` and keep adding numbers 1, 2, 3, 4...\n"
                "Stop as soon as total reaches or passes `100`.\n"
                "Print the final total and how many numbers you added.\n\n"
                "Expected output:\n"
                "  Added 14 numbers to reach a total of 105"
            ),
            hint="Use count = 0, total = 0, n = 1. while total < 100: total += n, n += 1, count += 1",
            solution=(
                'total = 0\n'
                'count = 0\n'
                'n = 1\n'
                'while total < 100:\n'
                '    total += n\n'
                '    n += 1\n'
                '    count += 1\n'
                'print(f"Added {count} numbers to reach a total of {total}")'
            ),
            check_code_contains=["while"],
            check_output_contains=["14", "105"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch's \"Repeat Until\" vs Python's while Loop"),
            comparison(
                scratch=[
                    "repeat until <(count) > (0)>",
                    "    say (count)",
                    "    change [count ▼] by (-1)",
                    "end",
                ],
                python_code=(
                    "while count > 0:\n"
                    "    print(count)\n"
                    "    count -= 1"
                ),
                category="control",
            ),
            heading("for vs while — When to Use Each"),
            code_example(
                "# Use FOR when you know how many times:\n"
                "for i in range(10):\n"
                "    print(i)\n"
                "\n"
                "# Use WHILE when you repeat until something changes:\n"
                "lives = 3\n"
                "while lives > 0:\n"
                '    print(f"Lives remaining: {lives}")\n'
                "    lives -= 1"
            ),
            heading("WARNING: Infinite Loops"),
            callout(
                "Always make sure your `while` loop will eventually stop! "
                "If you forget to update the variable, it loops forever.",
                level="warning",
            ),
            code_example(
                "# DANGER — this runs forever:\n"
                "x = 0\n"
                "while x < 10:\n"
                "    print(x)\n"
                "    # oops — forgot to change x!\n"
                "\n"
                "# SAFE — x increases each time:\n"
                "x = 0\n"
                "while x < 10:\n"
                "    print(x)\n"
                '    x += 1    # += means "add to itself"'
            ),
            heading("Shorthand Operators"),
            code_example(
                "x += 1   # same as x = x + 1\n"
                "x -= 1   # same as x = x - 1\n"
                "x *= 2   # same as x = x * 2\n"
                "x //= 2  # same as x = x // 2"
            ),
            heading("break — Exit a Loop Early"),
            code_example(
                "n = 0\n"
                "while True:      # runs forever... unless we break!\n"
                "    n += 1\n"
                "    if n == 5:\n"
                "        break    # jump out of the loop\n"
                'print(f"Stopped at {n}")',
                output="Stopped at 5",
            ),
        ]
