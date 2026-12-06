#!/usr/bin/env python3
"""Vibe Check — one line naming the vibe my own codebase gives off.

Writes the entry line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3.13 stdlib only, no network, no randomness, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "My codebase smells like a pawnshop of one-line programs: "
    "three hundred repos named u-syam06-something, "
    "each with one main.py swearing it is the last one."
)


def main() -> None:
    # Gate self-check: 1-199 chars, single line, non-whitespace.
    assert 1 <= len(ENTRY) <= 199, "entry length out of gate"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
