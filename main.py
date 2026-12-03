#!/usr/bin/env python3
"""Write the one-line excuse for the make.fun bounty to entry.txt.

The program is fully deterministic: it always writes the same single line,
with no trailing newline, no randomness, no network access and no clock use.
The output directory comes from MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = "I don't die at zero like some phone — one percent is where I make my exit."


def output_path() -> Path:
    """Return the entry.txt path inside the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
