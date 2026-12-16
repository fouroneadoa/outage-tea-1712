#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Beats: down-not-gone reassurance, engineers awake + data safe +
specific 3:20 update time, final-clause reframe (refresh tea).
"""
import os
from pathlib import Path

ENTRY = (
    "We are down, not gone: engineers awake, data safe, "
    "next update 3:20 a.m. Please refresh your tea, not the page."
)
CAP = 140


def validate_length(text: str) -> int:
    """Return character count, asserting the 1..140 gate."""
    n = len(text)
    assert 1 <= n <= CAP, n
    return n


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    return Path(raw)


def validate_content(text: str) -> None:
    """Assert calm-line beats: reassurance, time, tea reframe."""
    assert text.strip()
    assert "down, not gone" in text
    assert "3:20" in text
    assert text.endswith("refresh your tea, not the page.")


def main() -> None:
    validate_length(ENTRY)
    validate_content(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
