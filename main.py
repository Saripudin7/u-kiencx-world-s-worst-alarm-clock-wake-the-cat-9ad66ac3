#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — copies the pre-rendered
caption-free PNG (entry.png, 1024x1024) to the output directory.

Standard library only; no image library is needed at runtime because the
picture is rendered once, ahead of time, and shipped in this repository.

SPDX-License-Identifier: MIT
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
