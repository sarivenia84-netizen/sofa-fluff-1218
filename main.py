#!/usr/bin/env python3
"""Sofa Fluff Denial — golden retriever edition.

Reads entry.jpg and writes /output/entry.png using PIL.
"""

import os
import sys
from PIL import Image


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "entry.jpg")

    img = Image.open(image_path)
    # Ensure RGB mode
    if img.mode != "RGB":
        img = img.convert("RGB")
    # Ensure exact 1024x1024 size with LANCZOS resampling
    if img.size != (1024, 1024):
        img = img.resize((1024, 1024), Image.LANCZOS)

    # Create output directory if needed, then verify writability
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    if not os.access(output_dir, os.W_OK):
        print(f"Error: /output directory is not writable", file=sys.stderr)
        sys.exit(1)
    output_path = os.path.join(output_dir, "entry.png")
    try:
        img.save(output_path, "PNG")
    except OSError as e:
        print(f"Error saving PNG: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"Saved PNG to {output_path}")


if __name__ == "__main__":
    main()