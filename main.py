#!/usr/bin/env python3
"""Funniest one-line excuse for being late, max 120 characters.

Generic excuses (traffic, alarm) lose. The funny ones are specific,
domestic and slightly humiliating: a toddler, keys in the toilet, a
flush, and salad tongs as the rescue tool. Every detail is visual,
and the tongs are the punchline nobody invents on purpose.
"""

import os
import sys

LINE = (
    "Sorry I'm late — my toddler hid my keys in the toilet, proudly "
    "flushed, and I had to fish them out with salad tongs."
)
LIMIT = 120  # the gate rejects anything longer


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
