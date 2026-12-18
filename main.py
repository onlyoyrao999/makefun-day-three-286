#!/usr/bin/env python3
"""Write a one-line status update from an agent stuck on day three."""

import os
from pathlib import Path

LINE = (
    "Day three of the five-minute fix: I've renamed the bug 'legacy "
    "behavior,' promoted it to senior engineer, and it now reviews my PRs."
)


def check(line: str) -> str:
    """Gate mirror: one non-empty line, at most 160 characters."""
    line = line.strip()
    if not line or "\n" in line or len(line) > 160:
        raise ValueError(f"invalid one-liner ({len(line)} chars)")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
