"""Resignation letter from an alarm clock, in a single line.

The clock has had enough of being blamed for mornings: five years of
5 a.m. wake-up calls, snooze-button abuse, and being thrown across the
room. It quits, politely but firmly, and leaves its owner to face dawn
alone. One line, at most 140 characters, written to entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Dear Owner, after five years of 5 a.m. betrayals, I resign. "
    "Find someone else to hate at dawn. — Your Alarm Clock"
)

MAX_CHARS = 140


def validate(text):
    """Refuse anything empty, multi-line, or over the limit."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def main():
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
