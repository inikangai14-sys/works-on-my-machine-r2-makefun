#!/usr/bin/env python3
"""Write the one-line excuse to the make.fun output file."""

import os
from pathlib import Path

ENTRY = (
    "It works on my machine because I never pulled commit 4f2a91c, "
    "titled 'fix'; everyone else did, and installed the bug."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # write_bytes keeps the line exact: no trailing newline is added.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
