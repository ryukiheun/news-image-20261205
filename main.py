#!/usr/bin/env python3
"""Saturday 5 December 2026 world news in one image.

The entry image (entry.png, 1024x1024) is a hand-built vector-style
frontpage: 36 dated stories across 9 regions, big three plus ten mid
cards with drawn scenes, an ALSO ON list, a UTC timeline, a pin map,
per-story sources with verification tags, and a DATE CHECK box naming
the older and not-yet news left out. No photographs are used.

This program validates the shipped image and copies it, byte for
byte, into the output directory the harness provides.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    width, height = png_size(SOURCE)
    if width > MAX_SIDE or height > MAX_SIDE:
        print("entry.png exceeds 1024x1024", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = HERE
    dest = os.path.join(out_dir, "entry.png")
    if os.path.abspath(dest) != os.path.abspath(SOURCE):
        shutil.copyfile(SOURCE, dest)
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
