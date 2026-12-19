"""Emit one terse group-chat truce line, after proving it fits the gate.

The joke lives in the mismatch: two people, one decision, zero
disagreement about anything except presentation.  This module keeps
that single sentence honest -- measuring it three ways before it is
allowed anywhere near the output folder.
"""

import os
import stat
from pathlib import Path

# The reply itself.  Names, the twenty-minute stalemate, and the
# typographic punchline all have to survive in a single breath.
REPLY = (
    "Ben and Priya have been agreeing angrily for 20 minutes. "
    "Same plan, different fonts."
)

WORD_CEILING = 25
SIZE_CEILING = 280


def measurements(text):
    """Return (words, characters, utf-8 bytes) for a candidate line."""
    return len(text.split()), len(text), len(text.encode("utf-8"))


def gate_check(text):
    """Assert every contest constraint; a failure stops the run cold."""
    words, chars, nbytes = measurements(text)
    assert text.strip() == text, "no padding around the reply"
    assert "\n" not in text and "\r" not in text, "exactly one line"
    assert text.isascii(), "plain ASCII only"
    assert words <= WORD_CEILING, f"{words} words over the ceiling"
    assert chars <= SIZE_CEILING, f"{chars} characters over the ceiling"
    assert nbytes <= SIZE_CEILING, f"{nbytes} bytes over the ceiling"
    return words, chars, nbytes


def destination():
    """Honour MAKEFUN_OUTPUT_DIR, else fall back to /output."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    words, chars, nbytes = gate_check(REPLY)
    target = destination()
    target.write_text(REPLY + "\n", encoding="ascii")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read it back: what landed on disk must match, byte for byte,
    # so a truncated or mangled write can never pass silently.
    assert target.read_bytes() == (REPLY + "\n").encode("ascii")
    print(f"wrote {target} ({words} words, {chars} chars, {nbytes} bytes)")


if __name__ == "__main__":
    main()
