#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes one line (1-280 UTF-8 characters) promoting Indonesia so the
reader wants to book a flight, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python standard library only; fully deterministic.
"""

import os
import sys

ENTRY = (
    "Wake to sunrise over Bromo's sea of mist, eat rendang still warm "
    "from a Padang kitchen, then swim above coral reefs off Raja Ampat "
    "\u2014 Indonesia doesn't ask you to visit, it dares you to stay. "
    "Book the flight before the world catches on."
)


def main() -> int:
    text = ENTRY.strip()
    if text != ENTRY:
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    n = len(text.encode("utf-8"))
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters ({n} UTF-8 bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
