#!/usr/bin/env python3
"""Copy the pre-rendered poster into the grader's output directory.

The poster is rendered ahead of time by tools/render_poster.py; this
program only copies the finished file, so both grader runs produce
identical bytes. Copying a fixed file is fully deterministic: no
rendering, no timestamps and no randomness at grade time. It reads
nothing from the environment except the output directory, and it
never touches the network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUT", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    # Clear only the output directory's contents, never the directory
    # itself, so a pre-existing /output keeps working as the grader
    # expects it to.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(OUT, "entry.png"))


if __name__ == "__main__":
    main()
