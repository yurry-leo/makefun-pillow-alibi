#!/usr/bin/env python3
"""The Pillow's Alibi.

Writes one line to /output/entry.txt. Limit: 160 characters.
"""

import os
import sys

# Courtroom framing: the alarm count is the evidence, and the closing
# line draws the pillow's one firm boundary.
MESSAGE = (
    "Your Honor, he set 6 alarms, snoozed all 6, then blamed the furniture "
    "that held his head for 8 hours — I am a pillow, not his mother."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 160, f"entry is {len(line)} chars, gate allows 160"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
