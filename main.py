#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula — entry program.

One reusable fill-in formula plus one filled example, under 40 words
total and inside the 1-280 character gate.

Why this shape: a busy stranger opens mail that is addressed to them,
promises a measurable result for their team, names a timeframe, and
asks a small question instead of demanding a meeting. The slots are
the reusable part — swap the name, the result, the team and the
timeframe and the same line works for any recipient or offer. The
example proves the formula fills cleanly with concrete numbers
instead of vague claims like "boost productivity".
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Formula: [Name], [measurable result] for [their team] in "
    "[timeframe] — worth a look? "
    "Example: Maya, cut Acme's onboarding from 9 days to 4 — worth a look?"
)

MAX_CHARS = 280
MAX_WORDS = 39  # the task says fewer than 40 words in total


def validate(text: str) -> None:
    """Raise ValueError unless the entry satisfies every gate rule."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; limit is under 40")
    if "[" not in text or "]" not in text:
        raise ValueError("formula must contain fill-in slots")
    if "Example:" not in text:
        raise ValueError("entry must contain one filled example")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")


def output_path() -> Path:
    """Where the harness expects the entry, overridable for local tests."""
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate sees exactly len(ENTRY) characters.
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
