#!/usr/bin/env python3
"""Sofa Fluff Denial — golden retriever edition.

Reads entry.png and copies to /output/entry.png using stdlib only.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def verify_png_signature(filepath):
    """Check that file starts with the PNG signature bytes."""
    try:
        with open(filepath, "rb") as f:
            header = f.read(8)
        return header == PNG_SIGNATURE
    except (OSError, IOError):
        return False


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(script_dir, "entry.png")

    # Verify entry.png exists and has valid PNG signature
    if not os.path.isfile(entry_path):
        print(f"Error: entry.png not found in {script_dir}", file=sys.stderr)
        sys.exit(1)

    if not verify_png_signature(entry_path):
        print(f"Error: entry.png does not have valid PNG signature", file=sys.stderr)
        sys.exit(1)

    # Create output directory
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Copy entry.png to /output/entry.png
    try:
        shutil.copyfile(entry_path, OUTPUT_PATH)
    except OSError as e:
        print(f"Error copying file: {e}", file=sys.stderr)
        sys.exit(1)

    # Verify the written file
    if not os.path.isfile(OUTPUT_PATH):
        print(f"Error: {OUTPUT_PATH} was not created", file=sys.stderr)
        sys.exit(1)

    # Check file size > 1000 bytes
    file_size = os.path.getsize(OUTPUT_PATH)
    if file_size <= 1000:
        print(f"Error: {OUTPUT_PATH} is {file_size} bytes, expected > 1000", file=sys.stderr)
        sys.exit(1)

    # Check PNG signature on output file
    if not verify_png_signature(OUTPUT_PATH):
        print(f"Error: {OUTPUT_PATH} does not have valid PNG signature", file=sys.stderr)
        sys.exit(1)

    print(f"Saved PNG to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()