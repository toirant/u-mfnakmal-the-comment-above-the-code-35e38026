#!/usr/bin/env python3
"""Write one funny, painfully honest comment for the make.fun bounty
"The Comment Above the Code": the line a developer left above fragile
production code nobody dares touch."""

import os

ENTRY = (
    "// DO NOT TOUCH: this only works because a bug in a library we lost "
    "the source for cancels out a bug in this function."
)


def main() -> None:
    # The gate allows 1 to 200 characters of non-whitespace UTF-8 text.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry does not satisfy the 1-200 character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
