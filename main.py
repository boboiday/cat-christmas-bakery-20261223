#!/usr/bin/env python3
"""Serve the midnight bakery portrait to the output counter."""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    portrait = here / "entry.png"
    if not portrait.is_file():
        print("The bakery portrait is missing from its shelf; nothing to serve.", file=sys.stderr)
        return 1
    counter = Path("/output")
    counter.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(portrait, counter / "entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
