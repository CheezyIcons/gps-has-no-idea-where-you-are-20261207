#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun bounty entry.

Writes exactly one joke line to /output/entry.txt.

Gate (RULES): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only whitespace. Deterministic, no network, exits 0.
"""

import os

LINE = "Your destination is 3 minutes away. It has been 3 minutes away for the last 40 minutes. I remain optimistic."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader reads /output as a different user: the file must be
    # readable by anyone (mode 0644) by the time we exit.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
