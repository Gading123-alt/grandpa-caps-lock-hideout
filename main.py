#!/usr/bin/env python3
"""Grandpa's Caps Lock Cookie Confession — make.fun one-liner entry.

Writes a single grandpa text (126 characters, limit 200) to entry.txt
in MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

LINE = (
    "QUICK, HOW DO I TURN OFF CAPS LOCK BEFORE GRANDMA SEES THIS? "
    "HER GOOD COOKIES ARE IN MY TOOLBOX AND I BLAMED THE DOG - GRANDPA"
)


def main() -> None:
    # Gate guard: one line, 1-200 characters, never blank.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
