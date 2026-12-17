#!/usr/bin/env python3
"""Write the one-line excuse to the make.fun output file."""

import os
from pathlib import Path

ENTRY = (
    "My README says 'works on my machine' because mine never pulled "
    "commit 4f2a91c, 'fix'; everyone else did, and installed the bug."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # write_bytes keeps the line exact: no trailing newline is added.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
