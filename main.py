#!/usr/bin/env python3
"""GPS excuse entry for the make.fun bounty
"The GPS Swears It Was a Shortcut".

Writes the GPS's one-line excuse to /output/entry.txt.
Standard library only.
"""

import os

# The GPS's excuse, in its own voice: a specific wrong turn
# (the cemetery shortcut) defended with a straight face.
LINE = (
    "The cemetery shortcut saves eleven minutes, and in three "
    "years not one resident has ever complained about the traffic."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
