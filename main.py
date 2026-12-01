#!/usr/bin/env python3
"""Placard from 3026 — a single-sentence museum wall card.

Writes one deadpan wall-card sentence about a 2026 electric toothbrush
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Self-contained: no network, no files read, no secrets, deterministic output.
"""

import os
from pathlib import Path

ENTRY = (
    "Electric toothbrush, 2026: a vibrating wand with a replaceable head "
    "that buzzed for exactly two minutes while its owner held it against "
    "their teeth, because a small motor was trusted to do what a stick had "
    "done for centuries."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
