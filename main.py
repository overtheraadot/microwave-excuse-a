#!/usr/bin/env python3
"""The Microwave's Best Excuse -- make.fun entry (Account A / overtheraa).

Writes one one-line excuse from a microwave that stopped heating food
but keeps spinning, to /output/entry.txt.

The line was picked by pairwise comparison of five drafted candidates
against the judge brief in RULES.txt (excuse first, then surprise,
one-line economy, the appliance's own voice, kitchen-friendly):
the union/contract line won -- a deadpan excuse with one specific
detail, in the microwave's own voice, as a single sentence.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. The program verifies the gate
before writing and re-reads the file after writing to confirm it.
Deterministic, no network, no secrets, self-contained.
"""

import os
import sys

# The entry line (111 chars with the em dash, one sentence).
LINE = (
    "I didn't stop heating your food, I just unionized \u2014 "
    "spinning is in my contract, the heat was never negotiated."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MAX_CHARS = 280


def build_entry() -> str:
    """Return the entry line after checking every gate condition."""
    if not LINE or not LINE.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminating period, no second
    # sentence, hashtag or stage direction doing the work.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(LINE)} characters, over the {MAX_CHARS} cap"
        )
    LINE.encode("utf-8")  # raises if not valid UTF-8 text
    return LINE


def main() -> int:
    try:
        text = build_entry()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Re-read and confirm what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "written output differs from the entry"
    assert 1 <= len(written) <= MAX_CHARS
    assert written.strip()
    print(f"wrote {OUTPUT_PATH}: {len(written)} characters")
    print(written)
    print("gate check: OK (1..280 chars, non-blank UTF-8, single line)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
