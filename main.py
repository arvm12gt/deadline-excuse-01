#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

Writes the single entry line — one excuse, at most 120 characters — to
/output/entry.txt. The output is fully deterministic: the same fixed string
is written on every run, with no trailing newline, so two runs produce
byte-identical files.
"""

import os

EXCUSE = (
    "My neighbour Dave 'fixed' my Wi-Fi by unplugging the whole street, "
    "and now the street wants an apology from me."
)

MAX_EXCUSE_CHARS = 120  # competition cap: one line, at most 120 characters

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    if len(EXCUSE) > MAX_EXCUSE_CHARS:
        raise ValueError(
            f"excuse is {len(EXCUSE)} characters, over the "
            f"{MAX_EXCUSE_CHARS}-character cap"
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
