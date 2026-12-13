#!/usr/bin/env python3
"""Being Human: a one-sentence product review with a star rating.

Game language (tutorial, save point, level 30) collides with the
subscription metaphor, so the whole human experience reads like a
product nobody can cancel.
"""

import os
from pathlib import Path

ENTRY = (
    "No tutorial, no save point, back pain unlocks at level 30, "
    "and the subscription renews itself every morning: ★★☆☆☆"
)
MAX_CHARS = 180
MAX_WORDS = 25


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= MAX_WORDS
    assert ENTRY.endswith("★☆☆☆")  # the rating closes the sentence
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
