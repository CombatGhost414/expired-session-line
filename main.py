#!/usr/bin/env python3
"""Writes this entry's single line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Your session has expired. Your draft has been autosaved to the same folder "
    "as your childhood drawings and your five-year plan."
)


def write_entry(out_dir: Path) -> Path:
    """Write LINE into out_dir/entry.txt and return the file it wrote."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    return target


def main() -> None:
    write_entry(Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
