#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift.

Writes the entry to /output/entry.txt.
Python 3 standard library only; no network and no external files.
"""

import os

ENTRY = "Ho ho ho! In my defense, your letter said 'a pony,' and at 30,000 feet that sounds exactly like 'phony' — enjoy the inflatable horse, kiddo!"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200


def validate_entry(text: str) -> str:
    """Return text unchanged, or raise ValueError if it breaks the gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    quote_pairs = {'"': '"', "'": "'", "“": "”", "‘": "’"}
    if len(text) >= 2 and quote_pairs.get(text[0]) == text[-1]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if not text.startswith("Ho ho ho!"):
        raise ValueError("line must open in Santa's voice")
    lowered = text.lower()
    for beat in ("pony", "phony", "inflatable horse"):
        if beat not in lowered:
            raise ValueError(f"excuse is missing {beat}")
    return text


def write_entry(path: str = OUTPUT_PATH, text: str = ENTRY) -> str:
    """Validate, write, and read back the entry; return what was read."""
    validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    validate_entry(written)
    if written != text:
        raise ValueError("readback does not match the entry that was written")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
