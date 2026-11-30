#!/usr/bin/env python3
"""One Word Monday — entry: "buffering".

Monday morning, and the brain has not finished loading yet:
the weekend ended, the week started, and you are still
spinning, waiting for yourself to catch up. That is the
feeling — not the restart itself, but the slow, groggy
loading bar in between.
"""
import os

WORD = "buffering"

def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)

if __name__ == "__main__":
    main()
