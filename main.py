#!/usr/bin/env python3
"""Entry program: copy the bundled poster image to /output/entry.png.

Runs with no network and no dependencies beyond the standard library.
Set OUTPUT_FILE to override the destination for local testing.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "image.png")
DST = os.environ.get("OUTPUT_FILE", "/output/entry.png")


def main():
    os.makedirs(os.path.dirname(os.path.abspath(DST)), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
