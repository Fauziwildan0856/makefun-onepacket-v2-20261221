#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry writer."""

import os
from pathlib import Path

ENTRY = (
    "Whisk the seasoning packet with an egg yolk and cracked pepper, "
    "then toss the hot drained noodles through off the heat until every "
    "strand is glossy, peppery and carbonara-rich."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-180")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("read-back verification failed")
    if written.strip() != written or "\n" in written:
        raise RuntimeError("written entry is not a clean single line")


if __name__ == "__main__":
    main()
