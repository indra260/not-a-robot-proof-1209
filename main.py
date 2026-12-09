"""Not-a-robot proof: one sentence, at most twenty-five words."""

import os
from pathlib import Path

ENTRY = (
    "I found the only wet spot on the kitchen floor with my sock, "
    "then stepped in it again to confirm."
)


def validate(entry: str) -> None:
    """Gate: 1-250 chars, at most 25 words, exactly one sentence."""
    assert 1 <= len(entry) <= 250, len(entry)
    assert 1 <= len(entry.split()) <= 25, len(entry.split())
    assert entry.endswith(".") and entry.count(".") == 1
    assert "\n" not in entry


def main() -> None:
    validate(ENTRY)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
