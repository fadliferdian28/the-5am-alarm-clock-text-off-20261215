#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — writes one line to entry.txt."""

import os

ENTRY = "Morning. I cancelled your dreams — they were running over."
# 58 characters, inside the 1-140 gate, ends with a period.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
