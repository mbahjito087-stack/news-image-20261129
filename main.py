#!/usr/bin/env python3
"""Write the 29 November 2026 news image to /output/entry.png.

The front page is stored in this repository as asset.jpg. This program
only checks that file and copies it unchanged to the path the bounty
reads, so running it twice writes exactly the same bytes both times.
It needs nothing but the Python standard library and makes no network
calls.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "asset.jpg")
OUTPUT = "/output/entry.png"
SIZE_LIMIT = 1024 * 1024
SIDE_LIMIT = 1024


def die(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def frame_size(data):
    """Find the (width, height) of a JPEG by walking its segments.

    Fill bytes (extra 0xFF bytes before a marker code) are skipped, as
    the JPEG spec allows them; a marker is only read once the run of
    0xFF bytes ends.
    """
    if data[:2] != b"\xff\xd8":
        die("asset.jpg does not start with a JPEG SOI marker")
    offset = 2
    while offset + 3 < len(data):
        if data[offset] != 0xFF:
            die("asset.jpg has a broken segment at byte %d" % offset)
        while data[offset] == 0xFF:
            offset += 1
            if offset + 3 >= len(data):
                die("asset.jpg ends inside a marker")
        marker = data[offset]
        if marker == 0xD9:  # EOI before any frame header
            break
        if marker == 0xDA:  # scan data starts; frame header must precede it
            break
        seg_len = (data[offset + 1] << 8) | data[offset + 2]
        if seg_len < 2 or offset + 1 + seg_len > len(data):
            die("asset.jpg has a bad segment length at byte %d" % offset)
        if marker in (0xC0, 0xC1, 0xC2):  # baseline / extended / progressive
            if seg_len < 7:
                die("asset.jpg has a short frame header")
            height = (data[offset + 4] << 8) | data[offset + 5]
            width = (data[offset + 6] << 8) | data[offset + 7]
            return width, height
        offset += 1 + seg_len
    die("asset.jpg has no JPEG frame header")


def main():
    with open(ASSET, "rb") as handle:
        blob = handle.read()
    if len(blob) > SIZE_LIMIT:
        die("asset.jpg is %d bytes, above the 1 MiB limit" % len(blob))
    if blob[-2:] != b"\xff\xd9":
        die("asset.jpg is truncated (no JPEG EOI marker)")
    width, height = frame_size(blob)
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        die("asset.jpg is %dx%d, above the 1024x1024 limit"
            % (width, height))
    digest = hashlib.sha256(blob).hexdigest()
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as handle:
        handle.write(blob)
    with open(OUTPUT, "rb") as handle:
        copied = handle.read()
    if copied != blob:
        die("the file written to %s differs from asset.jpg" % OUTPUT)
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (OUTPUT, width, height, len(blob), digest))


if __name__ == "__main__":
    main()
