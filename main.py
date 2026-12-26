"""The 2 AM Fridge Excuse: one funny line, 100 characters or fewer.

Writes the line to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
output directory for local runs) and prints it.
"""

import os

LINE = "The cheese? I logged you at 1:57, 1:59, and 'definitely asleep' at 2:00."

assert len(LINE) <= 100, f"Line is {len(LINE)} characters; limit is 100."
assert len(LINE.split()) < 15, f"Line is {len(LINE.split())} words; must be under 15."
assert "\n" not in LINE, "Line must be a single line."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
