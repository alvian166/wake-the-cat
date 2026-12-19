"""World's Worst Alarm Clock: Wake the Cat.

Writes the entry picture to /output/entry.png. The picture is an original
cartoon: a frantic little alarm clock crashes cymbals and shouts through a
megaphone at a huge orange cat, who sleeps on blissfully and lazily covers
the megaphone with one paw. No text anywhere in the image.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    if not os.path.isfile(source):
        raise SystemExit(f"entry picture missing: {source}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
