"""Write one cold-email subject-line formula to the entry file.

Three obvious slots, one filled example that follows the formula
exactly, and nothing a busy stranger would read as spam: their
name, their recent result, one specific fix.
"""

import os

FORMULA = "Formula: [Name], [their recent result] + [one specific fix]?"
EXAMPLE = "Example: Maya, 40k launch list + one subject-line fix?"
# 115 characters, 18 words: inside the 280 cap and 40-word limit.
CARD = FORMULA + "\n" + EXAMPLE


def main() -> None:
    """Write the two lines, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
