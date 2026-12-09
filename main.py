"""Entry for the funniest not-a-robot proof bounty.

The whole submission is one sentence. This script keeps that sentence
in a single constant, checks it against the bounty gate, and writes it
to the output path the grader expects. Nothing here reads input, uses
the network, or depends on anything outside the standard library, so
every run produces byte-identical output.
"""

import os
from pathlib import Path

ENTRY = (
    "I have stubbed my toe on the same coffee table eleven times "
    "and still blame it for moving."
)


def validate(entry):
    """Enforce the gate: 1-250 chars, at most 25 words, one sentence."""
    if not 1 <= len(entry) <= 250:
        raise ValueError(f"entry length out of range: {len(entry)}")
    words = entry.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"word count out of range: {len(words)}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in entry:
        raise ValueError("entry must fit on one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have clean single spacing")


def main():
    validate(ENTRY)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
