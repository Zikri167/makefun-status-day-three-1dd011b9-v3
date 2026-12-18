#!/usr/bin/env python3
"""Write the one-line status update entry."""

import os

# Tightened wording: short status prefix, obligation lands last.
ENTRY = (
    "Update: day three of a five-minute task; "
    "I quit fixing it and now pay it child support."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "day three" in text, "entry must mention day three"
    assert "five-minute" in text, "entry must mention five-minute"
    # One sentence only, ending on the punchline.
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must be a single sentence"

    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
