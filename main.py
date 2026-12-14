#!/usr/bin/env python3
"""Emit the alarm clock's one-line excuse stored beside this program."""

import os
import sys
from pathlib import Path

ENTRY_LIMIT = 200


def load_entry(source):
    entry = source.read_text(encoding="utf-8")
    if not 1 <= len(entry) <= ENTRY_LIMIT or not entry.strip():
        raise ValueError("entry.txt must hold 1 to 200 characters of text")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry.txt must hold exactly one line")
    return entry


def destination():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir():
        folder = Path("/output")
    else:
        folder = Path.cwd() / "output"
    return folder / "entry.txt"


def main():
    source = Path(__file__).resolve().parent / "entry.txt"
    try:
        entry = load_entry(source)
    except (OSError, UnicodeDecodeError, ValueError) as problem:
        print(f"cannot emit entry: {problem}", file=sys.stderr)
        return 1
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry, encoding="utf-8", newline="")
    target.chmod(0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
