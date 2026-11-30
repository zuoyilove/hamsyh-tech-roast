#!/usr/bin/env python3
"""Write one tech roast to /output/entry.txt.

The entry is a single original one-liner. The grader runs this program
twice and both runs must produce identical output, so the text is fixed,
not generated.
"""

import os
from pathlib import Path

ROAST = "The AI promised to do my job, so now I spend all day grading its homework."
# Why this line: the setup is the familiar promise (AI does your job), and
# the payoff reverses it -- the AI hands in sloppy work and I am stuck
# checking it like a teacher. "Grading its homework" beats "fixing it":
# the role reversal is the joke, and the final beat lands harder. It lands
# on the technology, never on a person, and it aims at the specific,
# recognisable 2026 experience of babysitting an AI assistant's output,
# not the recycled printer/robot/cloud jokes. Shorter is better too: ties
# on judge win rate go to the smaller text in bytes.


def main() -> None:
    # The gate needs 1-160 characters of non-blank UTF-8 text; fail loudly
    # instead of writing an entry the sealed scorer would reject.
    if not 1 <= len(ROAST) <= 160 or not ROAST.strip():
        raise ValueError(f"roast is {len(ROAST)} characters, outside the 1-160 gate")
    if "\n" in ROAST:
        raise ValueError("roast must be a single line")
    # The harness may point the output elsewhere; default to /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
