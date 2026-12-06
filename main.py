"""Write the Dec 6 2026 news front page to /output/entry.png.

The image lives in this repository as entry.png. This program copies it
byte-for-byte to the output path the bounty expects. No network, no
randomness, no image processing: the file written is exactly the file
held in the repo, so repeated runs produce identical bytes.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    target_dir = "/output"
    target = os.path.join(target_dir, "entry.png")

    if not os.path.isfile(source):
        sys.stderr.write("entry.png not found next to main.py\n")
        return 1

    os.makedirs(target_dir, exist_ok=True)
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
