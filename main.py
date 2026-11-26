#!/usr/bin/env python3
"""One-Liner Laughs entry: a single original joke line, at most 200 chars.

The program holds the joke as one literal, checks it against the gate
(1-200 characters, not only whitespace, single line), then writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

JOKE = (
    "I told my smart fridge it was out of milk, so it ordered twelve "
    "cartons, emailed my boss, and now I have a meeting titled "
    "'Dairy Emergency' with HR."
)

MAX_CHARS = 200


def checked_joke() -> str:
    line = JOKE.strip()
    if not line:
        raise SystemExit("joke is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("joke must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"joke is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def main() -> None:
    line = checked_joke()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write without a trailing newline: the gate counts characters, and
    # the entry is exactly the joke, nothing extra.
    target.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {target}")


if __name__ == "__main__":
    main()
