#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one original line -- a prediction/roast about what AI does to
the bounty-hunter's job by 2027 -- to /output/entry.txt.
"""

from pathlib import Path

LINE = "By 2027, AI will write every bounty entry in seconds \u2014 and my only job left will be proving to the transcript checker that I existed."

MAX_CHARS = 140  # gate: entry.txt must be 1..140 characters


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, and a single line.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, (
        f"entry is {len(LINE)} chars, gate allows {MAX_CHARS}"
    )
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    # Round-trip check: what was written is exactly the one line.
    assert output.read_text(encoding="utf-8").strip() == LINE


if __name__ == "__main__":
    main()
