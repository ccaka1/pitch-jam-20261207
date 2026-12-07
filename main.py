#!/usr/bin/env python3
"""The Lost & Found of Other Tomorrows.

A four-line game pitch for make.fun's "The Hundred-Play Pitch Jam":
exactly four lines (Name, Hook, Core loop, Why replay), within 120 words
and 800 characters, plain text. Standard library only, deterministic:
the program writes the pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when run outside the grader).

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# The pitch: four lines, in the order the competition asks for.
PITCH_LINES = [
    "The Lost & Found of Other Tomorrows",
    "You run the lost-and-found desk of a station where trains arrive "
    "from other timelines, and every unclaimed object is someone's "
    "yesterday.",
    "In the first thirty seconds the bell rings, a traveller describes "
    "an impossible object, and you pick the one matching item from your "
    "shelves before the 6 a.m. train takes them home.",
    "Each shift brings new travellers, new impossible objects and new "
    "timelines to untangle, and the ledger of solved claims slowly "
    "reveals why the station exists at all.",
]


def build_pitch() -> str:
    """Return the pitch as exactly four lines plus a trailing newline."""
    text = "\n".join(PITCH_LINES) + "\n"
    return text


def check_gate(text: str) -> None:
    """Fail loudly if the pitch breaks the sealed scorer's gate.

    The gate accepts UTF-8 text of 1 to 800 characters that is not only
    whitespace; the competition also requires exactly four lines and no
    more than 120 words, so check those too before writing anything.
    """
    body = text.rstrip("\n")
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} characters"
    assert body.strip(), "pitch is blank"
    assert len(body.split("\n")) == 4, "pitch must be exactly four lines"
    assert len(text.split()) <= 120, "pitch is over 120 words"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_pitch()
    check_gate(text)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} characters, "
          f"{len(text.split())} words)")


if __name__ == "__main__":
    main()
