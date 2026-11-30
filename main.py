#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — entry program.

Writes one AI-generated picture of a dog to /output/entry.png.

The picture (assets/dog.jpg, generated for this entry) shows a tiny golden
retriever puppy in a hand-knitted cream sweater, looking straight at the
viewer with huge dark eyes and a slight head tilt, in warm golden-hour
window light. The program is deterministic, uses only the standard library,
reads no network, no environment secrets and no files outside this
repository: it copies the shipped picture to the output path and verifies
it against the competition gate before finishing.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "assets", "dog.jpg")
OUTPUT = "/output/entry.png"


def jpeg_dimensions(path):
    """Return (width, height) of a JPEG by parsing its SOF marker."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file (missing SOI marker)")
    pos = 2
    while pos < len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker at offset %d" % pos)
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no SOF marker found in JPEG")


def main():
    if not os.path.isfile(SOURCE):
        print("missing shipped picture: %s" % SOURCE, file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print("picture too large: %d bytes > %d" % (size, MAX_BYTES),
              file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(SOURCE)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("picture too big: %dx%d > %dx%d"
              % (width, height, MAX_DIMENSION, MAX_DIMENSION),
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    out_size = os.path.getsize(OUTPUT)
    # Re-verify the file actually written, not just the source we read.
    out_width, out_height = jpeg_dimensions(OUTPUT)
    if out_size > MAX_BYTES or out_width > MAX_DIMENSION \
            or out_height > MAX_DIMENSION:
        print("written output failed the gate", file=sys.stderr)
        return 1
    print("wrote %s (%dx%d JPEG, %d bytes)" % (OUTPUT, out_width, out_height,
                                               out_size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
