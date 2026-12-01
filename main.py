#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — entry program.
Writes one AI-generated cat picture to /output/entry.png.
The picture is the v2 white kitten (pink bow, knitted blanket, raised paw),
already resized to 1024x1024 JPEG, under 1 MiB, as the gate requires.
Run: python3 main.py --output out  (or MAKEFUN_OUTPUT_DIR=out)
"""
import argparse
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "cat-v2-1024.jpg"

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--output", default=None)
    args = p.parse_args()
    import os
    out_dir = Path(args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Gate requires PNG or JPEG, <=1 MiB, <=1024x1024. Our source is 1024x1024 JPEG, 164 KB.
    out = out_dir / "entry.png"
    # Keep JPEG bytes, but name it entry.png as the rules require /output/entry.png
    # The gate accepts PNG or JPEG by content, not only by extension.
    shutil.copyfile(SRC, out)
    print(f"wrote {out} ({out.stat().st_size} bytes, 1024x1024 JPEG)")

if __name__ == "__main__":
    main()
