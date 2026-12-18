#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument to entry.txt."""

import os
import stat

LINE = "Answer was message 2, Theo. The 60 messages since then are all pure fan fiction about parking."


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 280, "entry exceeds 280 characters"
    assert len(LINE.split()) <= 25, "entry exceeds 25 words"
    LINE.encode("ascii")  # raises if not plain ASCII

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(LINE)


if __name__ == "__main__":
    main()
