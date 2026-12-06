#!/usr/bin/env python3
"""One Line, One Excuse - make.fun bounty entry.

Writes a single funny sentence excusing another delay of a game
studio's biggest game to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Our biggest game is delayed again because main.py wrote its own "
    "excuse into entry.txt, and the three README badges approved it "
    "without reading a word."
)

OUTPUT_PATH = Path(os.environ.get("EXCUSE_OUTPUT", "/output/entry.txt"))


def check_entry_gate(text: str) -> None:
    """Gate: entry must be 1-200 chars, one line, not whitespace only."""
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry length {len(text)} outside 1-200 chars")
    if text.strip() == "" or "\n" in text:
        raise SystemExit("entry must be a single non-blank line")


def main() -> None:
    check_entry_gate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
