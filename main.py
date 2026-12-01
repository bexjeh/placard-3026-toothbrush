#!/usr/bin/env python3
"""Placard from 3026 — a single-sentence museum wall card.

Writes one deadpan wall-card sentence about a 2026 electric toothbrush
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Self-contained: no network, no files read, no secrets, deterministic output.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Electric toothbrush, 2026: a vibrating wand with a replaceable head "
    "that buzzed for exactly two minutes while its owner held it against "
    "their teeth, because a small motor was trusted to do what a stick had "
    "done for centuries."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Check the entry against the gate: UTF-8, 1-280 chars, non-blank,
    a single line, and exactly one sentence (a single terminal period,
    no other sentence ending punctuation). Raise ValueError with a clear
    message on failure.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a single period")
    if any(c in text for c in "!?"):
        raise ValueError("entry must contain no '!' or '?' sentence-ending punctuation")


def main() -> int:
    try:
        validate(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
