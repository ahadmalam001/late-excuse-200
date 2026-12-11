#!/usr/bin/env python3
"""Funniest one-line excuse for being late, 200 edition.

With more room, the excuse becomes a chain of small
betrayals: the calendar, the cat, and finally the bus,
each one innocent on its own.
"""

import os
from pathlib import Path

# The full chain of events, inside the 200-character cap.
EXCUSE_LINE = (
    "I left on time, but my calendar invite moved itself an hour "
    "earlier, my cat sat on my keys like a tiny bouncer, and the "
    "bus driver waved at me — from inside the departing bus."
)


def output_path() -> Path:
    """The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR
    redirects it for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # The cat has not commented. The cat never comments;
    # the cat simply remains seated on the evidence.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # The excuse arrives complete, unlike its author.
    target.write_text(EXCUSE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
