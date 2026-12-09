#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the commit subject for a Friday 5 PM
production hotfix -- to /output/entry.txt. Stdlib only, deterministic.
"""

import os

# The line: names what broke (the Friday 5 PM deploy took prod down)
# and that it is fixed (revert), in the fewest hard words, with the
# hour itself doing the work. No ticket noise, no exclamation marks.
LINE = "fix: revert Friday 5 PM deploy that took prod down"


def main() -> None:
    # Gate: 1-100 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 100 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
