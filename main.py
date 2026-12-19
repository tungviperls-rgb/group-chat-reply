#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument — make.fun entry v3.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).
Standard library only.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Ben and Priya have been agreeing angrily for 20 minutes. "
    "Same plan, different fonts."
)

MAX_WORDS = 25
MAX_CHARS = 280
MAX_BYTES = 280


def validate(line: str) -> None:
    """Assert the entry obeys every contest gate before writing it."""
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    # Tabs or double spaces would make the word count ambiguous to a
    # grader that splits differently, so reject them outright.
    assert "\t" not in line and "  " not in line, "single spaces only"
    words = line.split()
    assert len(words) <= MAX_WORDS, f"too many words: {len(words)}"
    assert len(line) <= MAX_CHARS, f"too many chars: {len(line)}"
    encoded = line.encode("ascii")  # raises if any non-ASCII sneaks in
    assert len(encoded) <= MAX_BYTES, f"too many bytes: {len(encoded)}"


def output_dir() -> Path:
    """Return the directory the grader expects the entry in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    validate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    payload = ENTRY + "\n"
    target.write_text(payload, encoding="ascii", newline="\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read back and confirm the file on disk is exactly the validated
    # line plus one trailing newline — no truncation, no extra lines.
    assert target.read_text(encoding="ascii") == payload, "entry.txt mismatch"


if __name__ == "__main__":
    main()
