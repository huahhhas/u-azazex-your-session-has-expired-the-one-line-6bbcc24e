#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt:
the expired-session login notice, rewritten as funny and painful.
Stdlib only.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 "
    "it left you, took your unsaved work, and didn\u2019t even leave a note."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
