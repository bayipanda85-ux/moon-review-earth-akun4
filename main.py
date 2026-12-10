"""The Moon's review of Earth, in one line.

Entry (139 characters):
    Four billion years pulling your tides, and your thank-you note is a flag,
    a footprint, and a species still waving at me through telescopes.

Why this line: the Moon speaks as the patient worker of four billion years --
it pulls the tides, it is the one thing Earth never stops looking at, and its
only reward so far is a flag, a footprint, and humans waving back through
telescopes. Concrete (tides, flag, footprint, telescopes), a little wounded,
a little funny, and it reads like a review: the customer finally got noticed,
and the tip was terrible.

This program validates the entry (non-empty, one line, at most 140
characters) and writes it to /output/entry.txt, the path the make.fun
harness reads for this bounty.
"""

import os
import sys

ENTRY = (
    "Four billion years pulling your tides, and your thank-you note is a flag, "
    "a footprint, and a species still waving at me through telescopes."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError unless the entry is a single non-blank line <= 140 chars."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    if not entry.endswith("."):
        raise ValueError("entry must be one sentence, ending with a period")
    if entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
