#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Commit voice, deadpan:
one renamed variable, 214 files at the ceremony, and diff stats
that admit everything while the message admits nothing.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "refactor: renamed one variable; 214 files attended the ceremony "
    "(+18,402 -18,401, no behavior change, allegedly)"
)


def main():
    # The gate accepts 1..140 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert "214 files" in LINE and LINE.startswith("refactor:")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
