#!/usr/bin/env python3
"""Copy the one-line excuse in entry.txt to the output dir.

No clock, no randomness, no network: the same bytes on every run.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    with open(SOURCE, "rb") as fh:
        data = fh.read()

    # Gate: UTF-8, 1-200 characters, not only whitespace. Fail loudly here
    # rather than ship an artifact the scorer would mark invalid.
    text = data.decode("utf-8")
    assert text.strip(), "entry.txt is blank"
    assert len(text) <= 200, "entry.txt is %d characters (max 200)" % len(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)

    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
