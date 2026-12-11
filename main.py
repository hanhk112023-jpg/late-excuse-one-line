#!/usr/bin/env python3
"""Funniest excuse for being late, squeezed into 120 characters.

Traffic and alarms are forgettable; a toddler, a toilet, a proud
flush and salad tongs give the judge a picture worth remembering.
"""
import os
import sys

EXCUSE = (
    "Sorry I'm late — my toddler hid my keys in the toilet, proudly "
    "flushed, and I had to fish them out with salad tongs."
)
CEILING = 120  # the whole apology must fit under this


def deliver():
    apology = " ".join(EXCUSE.split())[:CEILING].rstrip()
    where = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        directory = os.path.dirname(where)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(where, "w", encoding="utf-8") as sink:
            sink.write(apology + "\n")
        os.chmod(where, 0o644)
    except OSError as mishap:
        print(f"entry not saved ({mishap})", file=sys.stderr)
    print(apology)
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
