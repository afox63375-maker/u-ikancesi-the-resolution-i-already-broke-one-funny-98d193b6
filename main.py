#!/usr/bin/env python3
"""A resolution defeated by its own calendar invite.

The premise is simple: somebody vows to become more spontaneous and
then, without noticing the irony, treats spontaneity like a dentist
appointment. A fixed day and hour come first. Reminders follow, in
case the unplanned moment might otherwise slip by unnoticed. The
finishing touch is a backup plan — insurance purchased against the
terrifying possibility that being spontaneous might not go to plan.

Nothing in the line argues or excuses. The narrator reports all of
this as though it were progress, and that cheerful self-deception is
what makes the confession recognisable: the resolution was not
abandoned, it was project-managed to death.

This program's only job is to deliver that single line, unchanged,
to ``entry.txt`` in the output directory named by the environment.
"""

import os
import sys

# The entry itself: one sentence, kept as a single literal so its
# exact wording and length are obvious at a glance.
ENTRY = "I resolved to be more spontaneous this year, so I scheduled 'be spontaneous' for Saturday at 2 p.m., set two reminders, and made a backup plan."

# Competition shape: a single line of between 1 and 160 characters.
MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry(text):
    """Return a problem description, or None if the line is valid.

    The rules are checked in order of how badly they break the
    format: a blank line says nothing at all, an embedded line break
    makes it more than one line, and only then does length matter.
    """
    if not text or not text.strip():
        return "the entry is empty or whitespace-only"
    if "\n" in text or "\r" in text:
        return "the entry contains a line break"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return (
            f"the entry is {len(text)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} limit"
        )
    return None


def write_entry(text, output_dir):
    """Write the line plus a trailing newline; return the file path."""
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(destination, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
        stream.write("\n")
    return destination


def main():
    problem = check_entry(ENTRY)
    if problem is not None:
        print(f"cannot write entry: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    destination = write_entry(ENTRY, output_dir)
    print(f"entry.txt written to {destination} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
