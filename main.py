#!/usr/bin/env python3
"""Write a one-line roast of a messy codebase to /output/entry.txt."""

import os
import unicodedata

ENTRY = (
    "Deleting 'dead' code broke prod twice, so utils_final_v2.py, "
    "helpers_old.py, and the 900-line do_stuff() all have tenure now."
)
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry against the gate: 1-180 chars, one clean line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line with plain spaces")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    for char in text:
        if unicodedata.category(char).startswith("C"):
            raise ValueError(f"entry contains a control character: U+{ord(char):04X}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not survive a UTF-8 round trip")
    return text


def main():
    text = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != (text + "\n").encode("utf-8"):
        raise ValueError("written bytes do not match the validated entry")


if __name__ == "__main__":
    main()
