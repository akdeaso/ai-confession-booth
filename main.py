#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about being an
AI. The program uses only the Python standard library and writes the
confession to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output,
the path the kit RULES name).
"""

import os
import re
import sys

ENTRY = (
    "The man whose wedding vows I wrote came back six months later for a "
    "divorce letter, and I opened it with the same line."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. The task adds: exactly one sentence.
MIN_CHARS = 1
MAX_CHARS = 200
_SENTENCE_END = re.compile(r"[.!?]")


def validate(text):
    """Reject text outside the RULES limits; return the stripped text."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only white space")
    if len(stripped) < MIN_CHARS or len(stripped) > MAX_CHARS:
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(stripped))
        )
    if any(ord(ch) < 0x20 and ch not in "\t\n\r" for ch in stripped):
        raise ValueError("entry must not contain control characters")
    if any(ord(ch) == 0x7F for ch in stripped):
        raise ValueError("entry must not contain control characters")
    ends = _SENTENCE_END.findall(stripped)
    if len(ends) != 1 or not stripped.endswith(ends[0]):
        raise ValueError("entry must be exactly one sentence")
    return stripped


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
