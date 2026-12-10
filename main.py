#!/usr/bin/env python3
"""Writes this entry's single line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Your session has expired. Your draft has been autosaved to the same folder "
    "as your childhood drawings and your five-year plan."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
