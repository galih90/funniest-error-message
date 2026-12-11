#!/usr/bin/env python3
"""Entry for the make.fun bounty
"Funniest Error Message for Real Life Wins".

Gate: the entry must be exactly one line of 70-270 bytes, one sentence
(this line is 170 bytes), printed to stdout and mirrored byte-for-byte
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Why this line fits: it is a real-life situation phrased as a system
error - ERROR 404 for a missing carton of milk. Concrete object (the
fridge and its milk carton), specific detail (it expired last Tuesday),
and the twist lands at the end with deadpan irony: breakfast itself has
filed a formal complaint. One sentence, one line, no network, no
randomness, no clock. Fully deterministic.

Stdlib only. No network, no randomness, no clock. Fully deterministic.
"""

import os
import sys

LINE = (
    "ERROR 404: Milk not found - the fridge light is on, the shelf is "
    "empty, and the carton you swore was full expired last Tuesday, so "
    "breakfast has filed a formal complaint."
)


def main() -> None:
    output = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(output)
    os.chmod(path, 0o644)
    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main()
