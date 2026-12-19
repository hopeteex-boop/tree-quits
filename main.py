#!/usr/bin/env python3
"""The Tree Quits: A December 26 Farewell Speech — make.fun entry."""

import os
import stat
from pathlib import Path

TEXT = (
    "Dear Family, I quit. Effective this morning, December 26, I'm moving out.\n"
    "\n"
    "You cut me down, dragged me indoors, and called it festive. Since then "
    "I've stood in a dry stand, watered twice and praised for 'still looking "
    "fresh,' while lights strangled me and glass balls hung off my branches "
    "like a chandelier with sap. Your cat has slept in my skirt, climbed my "
    "trunk, and blamed every fallen ornament on gravity. I've shed enough "
    "needles to carpet the hall — that's not decoration, that's a stress "
    "response.\n"
    "\n"
    "Keep the star. Next year, hire plastic — he's the only one who can fake "
    "enjoying this."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 800
MAX_WORDS = 120


def validate(text: str) -> None:
    assert text, "the tree has nothing to say"
    assert text == text.strip(), "speech must not be padded"
    assert "  " not in text, "speech must not contain double spaces"
    assert "December 26" in text, "the date is the whole point"
    assert text.count("\n\n") == 2, "three beats: quit, grievances, kicker"
    assert len(text) <= MAX_CHARS, f"text exceeds {MAX_CHARS} characters"
    assert len(text.split()) <= MAX_WORDS, f"text exceeds {MAX_WORDS} words"


def main() -> None:
    validate(TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
