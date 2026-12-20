#!/usr/bin/env python3
"""Write one funny sentence about the plan for when the Wi-Fi dies."""

import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I will restart the router, then my life choices, "
    "then finally read the book I bought in 2019 to look interesting on "
    "the coffee table."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of range 1-240"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
