#!/usr/bin/env python3
"""Entry program for the 3 December 2026 world-news poster (v1).

The poster is already finished: make_image.py drew entry.png at build
time from the scene art in art/. This program does nothing but copy
those exact bytes to the output directory, so both grader runs write
identical output. Standard library only; no network, no randomness.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied", src, "->", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
