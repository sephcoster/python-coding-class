"""Lesson 8: Lists — storing collections of things."""

from lessons.base import Lesson, Exercise, heading, text, comparison, code_example, callout


class Lesson08(Lesson):
    number = 8
    title = "Lists"
    tagline = "Lists let you store many values in one variable — like a playlist, a scoreboard, or an inventory."
    objectives = [
        "Create and access items in a list",
        "Add, remove, and change list items",
        "Loop over a list and use common list methods",
    ]
    exercises = [
        Exercise(
            number=1,
            title="Your Top 5",
            description=(
                "Create a list called `top5` with 5 of your favorite things "
                "(games, foods, songs — anything!).\n"
                "Print the list, then print just the first and last items.\n\n"
                "Example:\n"
                "  ['Minecraft', 'Pizza', 'Guitar', 'Python', 'Soccer']\n"
                "  First: Minecraft\n"
                "  Last: Soccer"
            ),
            hint="Use top5[0] for first item. Use top5[-1] for last item.",
            solution=(
                'top5 = ["Minecraft", "Pizza", "Guitar", "Python", "Soccer"]\n'
                'print(top5)\n'
                'print(f"First: {top5[0]}")\n'
                'print(f"Last: {top5[-1]}")'
            ),
            check_code_contains=["["],
            check_output_contains=["First", "Last"],
        ),
        Exercise(
            number=2,
            title="Scoreboard",
            description=(
                "Start with this list of scores:\n"
                "  scores = [45, 78, 92, 61, 88]\n\n"
                "Print:\n"
                "  - The highest score\n"
                "  - The lowest score\n"
                "  - The total of all scores\n"
                "  - The average score\n\n"
                "Expected output:\n"
                "  High: 92\n"
                "  Low: 45\n"
                "  Total: 364\n"
                "  Average: 72.8"
            ),
            starter_code="scores = [45, 78, 92, 61, 88]",
            hint="Use max(scores), min(scores), sum(scores). Average = sum / len(scores).",
            solution=(
                'scores = [45, 78, 92, 61, 88]\n'
                'print(f"High: {max(scores)}")\n'
                'print(f"Low: {min(scores)}")\n'
                'print(f"Total: {sum(scores)}")\n'
                'print(f"Average: {sum(scores) / len(scores)}")'
            ),
            check_output_contains=["92", "45", "364"],
        ),
        Exercise(
            number=3,
            title="List Builder",
            description=(
                "Start with an empty list called `playlist`.\n"
                "Add at least 3 song names to it using `.append()`.\n"
                "Then print the list and its length.\n\n"
                "Example:\n"
                "  ['Song A', 'Song B', 'Song C']\n"
                "  My playlist has 3 songs."
            ),
            hint='playlist = []\nplaylist.append("Song Name")\nprint(f"My playlist has {len(playlist)} songs.")',
            solution=(
                'playlist = []\n'
                'playlist.append("Bohemian Rhapsody")\n'
                'playlist.append("Blinding Lights")\n'
                'playlist.append("Shape of You")\n'
                'print(playlist)\n'
                'print(f"My playlist has {len(playlist)} songs.")'
            ),
            check_code_contains=["append"],
            check_output_contains=["songs"],
        ),
    ]

    def sections(self) -> list:
        return [
            heading("Scratch Lists vs Python Lists"),
            comparison(
                scratch=[
                    "add [apple] to [fruits ▼]",
                    "item (1) of [fruits ▼]",
                    "length of [fruits ▼]",
                ],
                python_code=(
                    'fruits.append("apple")\n'
                    "fruits[0]         # index starts at 0!\n"
                    "len(fruits)"
                ),
                category="variables",
            ),
            heading("Creating Lists"),
            code_example(
                "# Empty list\n"
                "inventory = []\n"
                "\n"
                "# List with items\n"
                'fruits = ["apple", "banana", "cherry"]\n'
                "scores = [100, 85, 92, 78]\n"
                'mixed  = ["Alex", 13, True, 3.14]  # any types!'
            ),
            heading("Accessing Items — Indexes Start at 0!"),
            code_example(
                'colors = ["red", "green", "blue", "yellow"]\n'
                "#          0       1        2       3\n"
                "\n"
                "print(colors[0])   # red\n"
                "print(colors[2])   # blue\n"
                "print(colors[-1])  # yellow  (last item)\n"
                "print(colors[-2])  # blue    (second to last)",
                output="red\nblue\nyellow\nblue",
            ),
            heading("Modifying Lists"),
            code_example(
                'fruits = ["apple", "banana", "cherry"]\n'
                "\n"
                'fruits.append("date")       # add to end\n'
                'fruits.insert(1, "avocado") # insert at index 1\n'
                'fruits.remove("banana")     # remove by value\n'
                "fruits.pop()                # remove last item\n"
                'fruits[0] = "apricot"       # change an item\n'
                "\n"
                "print(len(fruits))          # how many items"
            ),
            heading("Useful List Operations"),
            code_example(
                "numbers = [3, 1, 4, 1, 5, 9, 2, 6]\n"
                "\n"
                "print(max(numbers))      # 9\n"
                "print(min(numbers))      # 1\n"
                "print(sum(numbers))      # 31\n"
                "print(sorted(numbers))   # [1, 1, 2, 3, 4, 5, 6, 9]\n"
                "print(5 in numbers)      # True"
            ),
        ]
