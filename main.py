#!/usr/bin/env python3
"""Entry for the make.fun bounty "The One Reply That Ends Any Group-Chat Argument".

Writes the single winning reply (25 words or fewer, one line) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output, and prints it.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "whoever types next is hosting thanksgiving for 14 people. "
    "i'll bring the napkins."
)


def main() -> None:
    # Guard the brief's gate: one line, 25 words or fewer.
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25, "entry exceeds the 25-word limit"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    # write_text keeps an existing file's mode; force 0644 either way.
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
