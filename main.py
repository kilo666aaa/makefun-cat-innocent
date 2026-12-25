"""Entry for the make.fun cat bounty.

Copies the shipped square 1024x1024 PNG of the innocent cat to
/output/entry.png. Standard library only: the grading image does not
declare Pillow, and the working directory is /, so the source is
resolved from this file's own location.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat-entry.png")
OUTPUT = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    os.chmod(OUTPUT, 0o644)
    print("The Cat Clearly Did Not Knock Over That Mug")


if __name__ == "__main__":
    main()
