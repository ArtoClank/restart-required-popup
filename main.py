"""The honest 'Restart Required to Install Updates' popup.

The popup admits what the update really did -- nudged the Start
button a few pixels and broke the printer again -- and what it
will cost: an unsaved email to the boss and 47 open tabs. Its
two buttons offer the usual fake choice. This program writes
that one line to /output/entry.txt; a different output path may
be passed as the first argument for local testing.
"""

import os
import sys

POPUP = (
    "Restart required, mid-meeting: we moved the Start button 4 pixels and "
    "broke your printer again. That unsaved email to your boss "
    "and 47 tabs must die for this. [Restart now] [In 4 minutes anyway]"
)


def main() -> None:
    # The gate accepts one UTF-8 line of 1 to 199 characters.
    assert 1 <= len(POPUP) <= 199 and "\n" not in POPUP
    if len(sys.argv) > 2:
        raise SystemExit("usage: python3 main.py [output-path]")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(POPUP)
    print(POPUP)


if __name__ == "__main__":
    main()
