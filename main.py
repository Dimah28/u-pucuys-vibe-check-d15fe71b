"""Vibe Check entry: one Python file writes one line about itself.

The program writes a single funny, specific sentence naming the vibe
this codebase gives off to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only, deterministic, no network, no fonts.
"""

import os
import sys

ENTRY = (
    "This codebase is one Python file whose entire personality is writing "
    "a sentence about itself, then counting its characters twice to make "
    "sure it stayed under 199, like a bouncer with a tape measure."
)


def validate_entry(text):
    """Gate: 1-199 characters, exactly one sentence, no padding."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    entry = validate_entry(ENTRY)
    # Count the characters a second time, like the bouncer in the line
    # itself: the entry claims it counts twice, so the program does too.
    if len(validate_entry(entry)) != len(ENTRY):
        raise ValueError("character count changed between checks")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
