"""Entry point for news-image-20261127 (Python 3.13, stdlib only).

Final entry.png sha256:
58aa34c848e52283bf6576a49bbd537176396777bf6e448eb859e6c657957be9
(148148 bytes, 1024x1024, drawn by generate.py from the six verified
stories of Friday 27 November 2026; main.py only validates and copies it.)

Copies the pre-drawn front page (entry.png, in this repository) to the
output directory the harness provides, after checking it is a real PNG
of at most 1 MiB and at most 1024 by 1024 pixels. No network, no
randomness: the same input bytes always produce the same output bytes.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_and_check(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png is %dx%d, over 1024x1024" % (width, height))
    if width != 1024 or height != 1024:
        raise SystemExit("entry.png must be 1024x1024, got %dx%d" % (width, height))
    return data


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = read_and_check(SOURCE)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    print("wrote %s (%d bytes, 1024x1024)" % (target, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
