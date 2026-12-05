"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single one-line roast of my own Wi-Fi network to
/output/entry.txt. The line is at most 180 characters long, a
single line of UTF-8 text, as the make.fun competition requires.

The program uses only the Python standard library, takes no input,
and always produces the same output, so the result is deterministic.
"""

import os
import sys

# The entry: one roast of my Wi-Fi, a single line.
# Full bars everywhere except where I actually sit, and it always
# quits mid-sentence -- a coward with great posture.
ROAST = (
    "My Wi-Fi has full bars everywhere except where I sit, and it "
    "drops mid-sentence like it heard something it didn't like -- "
    "a coward with great posture."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 180


def validate_line(line):
    """Check that the entry is a single line within the length limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, not multiple lines")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters long, but a one-line entry must be "
            "between %d and %d characters"
            % (len(line), MIN_LENGTH, MAX_LENGTH)
        )


def main():
    """Validate the roast and write it to the output file."""
    validate_line(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    print("wrote %d characters to %s" % (len(ROAST), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
