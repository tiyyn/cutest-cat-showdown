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
from pathlib import Path
from PIL import Image

PICTURE = Path(__file__).resolve().parent / "cat-v2-1024.jpg"
MAX_BYTES = 1_048_576

def check_picture():
    with Image.open(PICTURE) as photo:
        if photo.format != "JPEG":
            raise SystemExit(f"picture must be JPEG, got {photo.format}")
        if photo.size != (1024, 1024):
            raise SystemExit(f"picture must be 1024x1024, got {photo.size}")
    if PICTURE.stat().st_size > MAX_BYTES:
        raise SystemExit("picture is over the 1 MiB limit")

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
