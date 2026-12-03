#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one deadpan line to /output/entry.txt: the funniest excuse for
being late to work. Standard library only, fully deterministic.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 my smartwatch thought I'd fallen, called an "
    "ambulance, and I spent twenty minutes convincing the paramedics "
    "I was just sitting down."
)


def main() -> int:
    # Self-check against the bounty gate before writing anything: the
    # entry must be UTF-8 text of 1 to 159 characters, a single line,
    # and more than whitespace. Fail loudly instead of shipping a
    # line the sealed scorer would refuse.
    if not 1 <= len(LINE) <= 159:
        print(f"error: line is {len(LINE)} characters, must be 1-159",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
