"""2 AM fridge entry: the excuse, delivered to /output/entry.txt.

A smart fridge caught with empty shelves does what any caught
appliance would do: it pleads accomplice, never culprit.
"""

import os

# Fourteen words, well inside the hundred-character gate. The snacks
# get the agency, the fridge keeps only the door.
LINE = "I ate nothing; the snacks staged a midnight escape and I held the door."


def main() -> None:
    """Write the excuse where the harness reads it, and echo it once."""
    # Both gates, checked before a word leaves the kitchen.
    assert len(LINE) <= 100 and len(LINE.split()) < 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
