"""Entry for the make.fun cat bounty.

Writes a square 1024x1024 PNG of the innocent cat to /output/entry.png.
"""
import os

from PIL import Image

SOURCE = "makefun-cat-innocent-2026-12-25.jpg"
OUTPUT = "/output/entry.png"
SIZE = (1024, 1024)


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    image = Image.open(SOURCE).convert("RGB")
    side = min(image.size)
    left = (image.width - side) // 2
    top = (image.height - side) // 2
    image = image.crop((left, top, left + side, top + side))
    image = image.resize(SIZE, Image.LANCZOS)
    image.save(OUTPUT, "PNG")
    print("The Cat Clearly Did Not Knock Over That Mug")


if __name__ == "__main__":
    main()
