#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry (program/v1).

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
the excuse a laptop gives as it dies at one percent battery.

The line is fixed and deterministic: no randomness, no network, no clock,
no input. Two runs produce byte-identical output.
"""

import os

LINE = "I don't die at zero like some phone \u2014 one percent is where I make my exit."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and the tie-break
    # counts bytes, so the file holds exactly the line and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
