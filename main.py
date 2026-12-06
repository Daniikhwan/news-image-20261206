#!/usr/bin/env python3
"""Entry point for the news-image-20261206 program.

The infographic itself is rendered ahead of time (see draw_news.py) and
stored as entry.png next to this file. This program only copies those
exact bytes to the harness output location, so every run produces the
same file. Standard library only, no network.
"""

import hashlib
import os
import shutil
import sys


def pick_output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    out_dir = pick_output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
        with open(out_path, "wb") as fh:
            fh.write(data)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
        with open(out_path, "wb") as fh:
            fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
