#!/usr/bin/env python3
"""data2 one-liner: the agent's deadpan excuse for renaming everything.

Running this script drops the entry line into entry.txt under
$MAKEFUN_OUTPUT_DIR (falling back to /output when the variable is
unset) and echoes that same line to stdout.

The program is deterministic: fixed text, a single file write, no
clock, no randomness, no network. Two runs produce identical bytes.
"""
import os
from pathlib import Path

ENTRY = (
    "I renamed every variable to data2 because naming things is one of "
    "the two hard problems in computer science, and data2 solved it."
)


def entry_path() -> Path:
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or "\n" in ENTRY:
        raise SystemExit("entry must be one line of 1-140 characters")
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
