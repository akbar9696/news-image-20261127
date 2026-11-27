"""Ship the front page for news-image-20261127.

Final entry.png sha256:
3c5dcd603403e1d83fbf5e65306a884520757adc8bbafe2210147ebd4572a06e
(115588 bytes, 1024x1024, drawn by generate.py from the six verified
stories of Friday 27 November 2026; this file only checks and copies it.)

The finished page lives in this folder as entry.png (drawn by
generate.py). This program only checks that file and hands it to the
harness: it must be a real PNG, no bigger than 1 MiB, exactly
1024 by 1024, and the copy written to the output folder must match
the source byte for byte. Python 3.13, standard library only,
no network and no randomness.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
LIMIT = 1_048_576
EDGE = 1024
SIGNATURE = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))


def fail(message):
    raise SystemExit("entry check failed: " + message)


def load_png():
    try:
        blob = SOURCE.read_bytes()
    except OSError as exc:
        fail("cannot read entry.png (%s)" % exc)
    if len(blob) > LIMIT:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(blob))
    if not blob.startswith(SIGNATURE):
        fail("entry.png does not start with the PNG signature")
    if blob[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one belongs")
    width_px = int.from_bytes(blob[16:20], "big")
    height_px = int.from_bytes(blob[20:24], "big")
    if (width_px, height_px) != (EDGE, EDGE):
        fail("entry.png is %dx%d, expected 1024x1024"
             % (width_px, height_px))
    return blob


def deliver(blob):
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    Path(target_dir).mkdir(parents=True, exist_ok=True)
    target = Path(target_dir) / "entry.png"
    target.write_bytes(blob)
    print("wrote %s (%d bytes, 1024x1024)" % (target, len(blob)))
    return 0


if __name__ == "__main__":
    sys.exit(deliver(load_png()))
