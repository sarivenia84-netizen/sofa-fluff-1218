#!/usr/bin/env python3
"""Sofa Fluff Denial — golden retriever edition.

Reads entry.jpg and writes /output/entry.png using PIL.
"""

import os
from PIL import Image


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "entry.jpg")

    img = Image.open(image_path)
    img = img.convert("RGB")
    img = img.resize((1024, 1024))

    os.makedirs("/output", exist_ok=True)
    output_path = "/output/entry.png"
    img.save(output_path, "PNG")

    print(f"Saved PNG to {output_path}")


if __name__ == "__main__":
    main()