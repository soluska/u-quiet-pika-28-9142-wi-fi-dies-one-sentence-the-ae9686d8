#!/usr/bin/env python3
"""Write one funny sentence about the plan for when the Wi-Fi dies."""

import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I will restart the router, then my life choices, "
    "then finally read the book I bought in 2019 to look interesting on "
    "the coffee table."
)


def check_entry(entry: str) -> None:
    """Stricter self-checks so the single-sentence entry stays clean."""
    assert 1 <= len(entry) <= 240, f"entry length {len(entry)} out of range 1-240"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    for bad in ("\n", "\r", "\t", "\x0b", "\x0c"):
        assert bad not in entry, "entry must be a single line without tabs"
    lowered = entry.lower()
    for link_marker in ("http://", "https://", "www.", "://"):
        assert link_marker not in lowered, "entry must not contain links"
    assert "@" not in entry, "entry must not contain @ handles"
    assert entry.count(".") >= 1, "entry should read as a sentence"
    assert "  " not in entry, "entry must not contain double spaces"


def main() -> None:
    check_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    # Round-trip check: what landed on disk must match exactly.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "written file does not round-trip exactly"
    assert written.rstrip("\n") == ENTRY, "written sentence differs from ENTRY"
    assert "\n" not in written.rstrip("\n"), "written file must be a single line"
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
