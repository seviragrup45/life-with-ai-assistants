#!/usr/bin/env python3
"""One-line real laughs: life with AI assistants, max 140 characters.

Writes the entry to /output/entry.txt, or to the path given as argv[1].
Stdlib only and deterministic: every run writes identical bytes.
"""

import sys
from pathlib import Path

ENTRY = "My AI assistant reminded me to drink water, then confidently summarized the empty glass I hadn't poured yet."
MAX_CHARS = 140


def validate(entry: str) -> None:
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty without edge whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be one clean line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")


def main() -> None:
    validate(ENTRY)
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
