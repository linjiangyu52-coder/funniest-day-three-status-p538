#!/usr/bin/env python3
"""One-line status update from an agent stuck on day three.

The whole entry is a single deadpan sentence: the agent confesses the
five-minute task was done on day one and the delay since has been
purely reputational. The program writes that line to
/output/entry.txt (the file the competition gate reads), after
checking it stays a true one-liner inside the 160-character cap, and
echoes it to stdout.
"""

import os

TITLE = "Finished on Day One, Reporting on Day Three"

LINE = (
    "Day three: I actually finished the five-minute task on day one — "
    "I've just spent two days deciding whether telling you now makes "
    "the wait look worse."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("status update must be a single line")
    if not line.strip():
        raise ValueError("status update must not be blank")
    if len(line) + 1 > MAX_CHARS:  # +1 for the trailing newline
        raise ValueError(f"status update exceeds {MAX_CHARS} characters")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
