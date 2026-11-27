#!/usr/bin/env python3
"""Entry point for THE WORLD TODAY, 27 November 2026.

Copies the pre-painted front page (entry.png, painted at build time by
render.py) to /output/entry.png. Standard library only, no network, and
the copy is byte-identical on every run: the program reads the PNG,
checks its signature, size and dimensions, writes it out, then verifies
the written bytes against the source before reporting success.
"""
import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576
WANT_W, WANT_H = 1024, 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if data[:8] != PNG_MAGIC:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("entry.png is over 1 MiB", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WANT_W, WANT_H):
        print("entry.png is %dx%d, want 1024x1024" % (width, height),
              file=sys.stderr)
        return 1
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    with open(dst, "rb") as fh:
        back = fh.read()
    if back != data:
        print("written bytes differ from entry.png", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (dst, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
