#!/usr/bin/env python3
"""Write the one-line entry for the overslept-excuse contest."""

import os
from pathlib import Path

ENTRY = (
    "I dreamed I got dressed, took the 7:42 train, and answered 43 emails"
    "—my brain clocked out before I clocked in."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    # Self-check against the contest cap before writing anything.
    assert 85 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, cap is 120"
    assert "\n" not in ENTRY, "entry must be a single line"
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
