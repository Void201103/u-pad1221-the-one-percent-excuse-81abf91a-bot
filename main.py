"""The One Percent Excuse -- deterministic one-line entry writer.

Writes exactly one line (no trailing newline) to entry.txt inside the
output directory given by MAKEFUN_OUTPUT_DIR (default /output). The
output is a fixed constant, so every run produces byte-identical
results regardless of environment, time, or invocation order.

Design notes:

- The entry is a single hardcoded string constant. Nothing is read
  from the environment, the clock, or the network, so the bytes on
  disk can only ever be one value.
- The file is written with an explicit UTF-8 encoding and no trailing
  newline, matching the bounty requirement of one line, 74 characters.
- main() only resolves the output directory; write_entry() does the
  actual write, which keeps the side effect in one obvious place.
"""

import os
from pathlib import Path

ENTRY = "I don't die at zero like some phone — one percent is where I make my exit."


def write_entry(out_dir: Path) -> Path:
    """Write ENTRY to entry.txt inside out_dir; return the file path."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir)


if __name__ == "__main__":
    main()
