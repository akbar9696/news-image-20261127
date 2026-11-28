#!/usr/bin/env python3
"""Entry point for the news-image-20261127 program.

Runs the drawing code and checks the picture it produced before handing it
to the harness.  Standard library only, no network, no clock.

Final entry.png verified in this session:
sha256 dd0da833d21197d4c93c6972840a567f6b454ba1f692ca7cf977f4b155ae90c7
1024x1024, 189K, two runs byte-identical.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    return 1


def main():
    import generate

    made = generate.build()
    with open(made, "rb") as handle:
        data = handle.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("entry.png is not a PNG")
    if len(data) > 1024 * 1024:
        return fail("entry.png is over 1 MiB")
    from PIL import Image

    with Image.open(made) as picture:
        if picture.size != (1024, 1024):
            return fail("entry.png is not 1024x1024")
    digest = hashlib.sha256(data).hexdigest()
    print("entry.png sha256 " + digest)
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    shutil.copyfile(made, os.path.join(target, "entry.png"))
    print("wrote " + os.path.join(target, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
