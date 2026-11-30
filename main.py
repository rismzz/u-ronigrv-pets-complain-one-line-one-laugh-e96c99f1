#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — a cat's grievance about its human.
Writes the line verbatim to entry.txt.

The cat's complaint: the laptop is the warmest seat in the house, and
the human keeps stealing it back just to type his little emails on it.
It is a complaint only a cat would make — the laptop is not a tool to
the cat, it is a heated bed that happens to be occupied by a human —
and the punchline ("his little emails") shrinks the human's important
work down to a trivial errand, which is exactly how a cat sees it.
The grievance is built from one small daily detail — a warm laptop —
not a generic pet complaint about walks, dinner, or the vacuum.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "The laptop is the warmest seat in this house and he keeps stealing it back just to type his little emails on it."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
