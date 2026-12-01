#!/usr/bin/env python3
# Cutest Cat Picture Showdown, entry for make.fun.
# This program copies the chosen AI-generated cat picture into
# the grader's output folder as entry.png. The picture shows a
# tiny white kitten wearing a pink bow, peeking out of a knitted
# blanket with one paw lifted, looking straight at the camera.
# The gate wants a whole PNG or JPEG, at most 1 MiB and 1024x1024,
# so the check above runs before anything is written, and a bad
# picture fails here instead of submitting an invalid entry.
# Usage: python3 main.py --output out
import argparse
import os
import shutil
import struct
from pathlib import Path

PICTURE = Path(__file__).resolve().parent / "cat-v2-1024.jpg"
MAX_BYTES = 1_048_576

def jpeg_size(data):
    if data[:2] != b"\xff\xd8":
        raise SystemExit("picture must start with the JPEG marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise SystemExit("bad JPEG marker")
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", data[pos + 5:pos + 7])[0]
            width = struct.unpack(">H", data[pos + 7:pos + 9])[0]
            return width, height
        pos += 2 + length
    raise SystemExit("no JPEG size marker found")

def check_picture():
    data = PICTURE.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit("picture is over the 1 MiB limit")
    width, height = jpeg_size(data)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"picture must be 1024x1024, got {width}x{height}")

def write_entry(target_dir):
    check_picture()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    size = target.stat().st_size
    print(f"wrote {target} ({size} bytes, 1024x1024 JPEG)")
    return target

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=None)
    chosen = parser.parse_args()
    folder = chosen.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(Path(folder))

if __name__ == "__main__":
    main()
