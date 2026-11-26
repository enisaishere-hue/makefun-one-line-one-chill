#!/usr/bin/env python3
"""One Line, One Chill -- make.fun entry.

Writes one line of horror -- a single sentence, under 200
characters, that has to frighten a reader in one breath -- to
entry.txt inside the output directory.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable (default /output). A first command-line argument, if given,
overrides it, but the program never requires one: the grader runs it
with no arguments at all.
"""

import os
import sys

CHILL = (
    "I waved at my reflection; it waved back half a second late, "
    "and it hasn\u2019t stopped since."
)


def confirm(path):
    """Read the entry back and refuse a bad one: exact line, one line,
    one sentence, under 200 characters, UTF-8."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    if text != CHILL + "\n":
        print("entry.txt does not match the chill exactly", file=sys.stderr)
        return False
    if text.count("\n") != 1 or len(CHILL) > 199:
        print("entry.txt failed the one-line check", file=sys.stderr)
        return False
    return True


def main(argv):
    # The brief wants one sentence under 200 characters; refuse loudly
    # instead of writing an entry the gate would reject.
    if not 1 <= len(CHILL) <= 199 or CHILL.count(".") > 1:
        print("chill must be one sentence under 200 characters, got %d"
              % len(CHILL), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CHILL + "\n")
    if not confirm(path):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
