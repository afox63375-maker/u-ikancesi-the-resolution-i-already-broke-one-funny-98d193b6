#!/usr/bin/env python3
"""The Resolution I Already Broke — one funny line.

How the joke is put together:

Most broken resolutions fail by weakness: the cake wins, the alarm
wins, the sofa wins. This one fails by administration. The speaker
wants to be spontaneous and immediately does the least spontaneous
thing available — opening a calendar. That contradiction is the whole
engine, so the first half stays deadpan and lets the reader spot the
problem a beat before the speaker does.

The details then escalate in threes, each one more organised than the
last: a fixed slot (Saturday at 2 p.m.), two reminders in case
spontaneity is forgotten, and finally a backup plan, which is where
the laugh is parked. A backup plan for being unplanned is the purest
confession in the line, so it gets the final position with nothing
after it to soften the landing.

It is also a confession rather than an excuse. Nobody else is blamed,
no loophole is argued, and the speaker clearly believes this counts
as progress — which is exactly the self-deception that makes a
January resolution recognisable to anyone who has ever made one.
"""

import os
import sys

LINE = (
    "I resolved to be more spontaneous this year, so I scheduled "
    "'be spontaneous' for Saturday at 2 p.m., set two reminders, "
    "and made a backup plan."
)

MAX_LENGTH = 160


def validate(line: str) -> None:
    """Enforce the competition's shape: one line, 1-160 characters."""
    if not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no line breaks")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; "
            f"the limit is 1-{MAX_LENGTH}"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    print(f"wrote {len(LINE)}-character line to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
