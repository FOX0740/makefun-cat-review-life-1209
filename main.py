#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one original line, in a cat's voice, reviewing its human's
life choices, to /output/entry.txt. Gate: 1-199 characters of UTF-8
text, not only white space.
"""

import os
import sys

ENTRY = (
    "He traded his twenties for a job title, his evenings for a woman "
    "who shuts doors, and my sunbeam for a standing desk. "
    "One star \u2014 would not re-adopt."
)

MIN_CHARS = 1
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Outputs must be world-readable for the grader.
    os.umask(0o022)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read-back verification: re-read the file and assert it holds
    # exactly the entry, within the gate.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        contents = f.read()

    text = contents.rstrip("\n")
    assert text == ENTRY, "read-back mismatch: file content != entry"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry length {len(text)} outside gate "
        f"[{MIN_CHARS}, {MAX_CHARS}]"
    )
    assert text.strip(), "entry is only white space"
    # Strengthened verification: the file must be exactly one line,
    # with no stray blank lines or trailing spaces, and its UTF-8
    # byte length must stay within the gate as well.
    assert "\n" not in text, "entry spans more than one line"
    assert text == text.strip(), "entry has leading/trailing spaces"
    assert len(contents.encode("utf-8")) <= MAX_CHARS + 1, (
        "entry file too large in bytes"
    )
    assert contents.endswith("\n") and contents.count("\n") == 1, (
        "entry file must end with exactly one newline"
    )

    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
