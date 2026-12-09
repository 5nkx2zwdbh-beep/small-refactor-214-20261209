#!/usr/bin/env python3
"""Entry program for the small-refactor one-liner bounty.

Behaviour is intentionally boring: validate the fixed line against
the 140-character gate, then drop it into entry.txt under the
output directory named by MAKEFUN_OUTPUT_DIR (fallback /output).
No randomness, no network, standard library only.
"""

import os

ENTRY_LINE = (
    "refactor: renamed one variable; 214 files attended the ceremony "
    "(+18,402 -18,401, no behavior change, allegedly)"
)
MAX_CHARS = 140


def validate(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line length {len(line)} outside gate")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be a single trimmed line")
    if "214 files" not in line:
        raise ValueError("the ceremony needs its 214 files")


def main():
    validate(ENTRY_LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_LINE + "\n")
    print(f"wrote {destination} ({len(ENTRY_LINE)} characters)")


if __name__ == "__main__":
    main()
